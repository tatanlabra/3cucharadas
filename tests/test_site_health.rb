require 'minitest/autorun'
require 'tmpdir'
require 'fileutils'
require 'open3'
require 'json'
require 'rbconfig'
require_relative '../scripts/lib/site_health'

class SiteHealthTest < Minitest::Test
  ROOT = File.expand_path('..', __dir__)
  def contract
    YAML.safe_load_file(File.join(ROOT, 'docs/contracts/site-health.yaml'))
  end
  def test_contract_has_real_phases
    assert SiteHealth.validate_contract(contract)
    broken = contract
    broken['phases'] = []
    assert_raises(RuntimeError) { SiteHealth.validate_contract(broken) }
    broken = contract
    broken['phases'][2]['falsified_by'] = ''
    assert_raises(RuntimeError) { SiteHealth.validate_contract(broken) }
  end
  def test_runtime_drift_red_then_green
    Dir.mktmpdir do |dir|
      %w[.nvmrc package.json package-lock.json Gemfile.lock .gitlab-ci.yml].each { |file| FileUtils.cp(File.join(ROOT, file), dir) }
      assert_empty SiteHealth.runtime_violations(dir, contract)
      path = File.join(dir, '.gitlab-ci.yml')
      original = File.read(path)
      File.write(path, original.sub('NODE_VERSION: "26.15.1"', 'NODE_VERSION: "24.18.0"'))
      assert_includes SiteHealth.runtime_violations(dir, contract), 'node CI drift'
      File.write(path, original)
      assert_empty SiteHealth.runtime_violations(dir, contract)
    end
  end

  def test_workflow_yaml_rejects_empty_and_unquoted_colon_then_recovers
    assert_operator SiteHealth.validate_workflows(ROOT), :>, 0
    Dir.mktmpdir do |dir|
      assert_raises(RuntimeError) { SiteHealth.validate_workflows(dir) }
      FileUtils.mkdir_p(File.join(dir, '.github/workflows'))
      path = File.join(dir, '.github/workflows/check.yml')
      File.write(path, "jobs:\n  check:\n    env:\n      MODE: expression('maintenance: drafts-only')\n")
      assert_raises(Psych::SyntaxError) { SiteHealth.validate_workflows(dir) }
      File.write(path, "jobs:\n  check:\n    env:\n      MODE: \"expression('maintenance: drafts-only')\"\n")
      assert_equal 1, SiteHealth.validate_workflows(dir)
    end
  end

  def test_public_css_uses_the_live_version_and_rejects_missing_evidence
    assert_raises(RuntimeError) { SiteHealth.public_css_url('<html></html>') }
    assert_raises(RuntimeError) { SiteHealth.public_css_url('<link href="/assets/css/main.css?v=1"><link href="/assets/css/main.css?v=2">') }
    assert_equal 'https://3cucharadas.cl/assets/css/main.css?v=42', SiteHealth.public_css_url('<link rel="stylesheet" href="/assets/css/main.css?v=42">')
  end

  def test_catastro_cache_versions_reject_missing_stale_and_duplicate_assets
    html = File.read(File.join(ROOT, 'catastro_sii_brecha/index.html'))
    assert_equal 2, SiteHealth.catastro_asset_urls(html, ROOT).length
    assert_raises(RuntimeError) { SiteHealth.catastro_asset_urls('', ROOT) }
    assert_raises(RuntimeError) { SiteHealth.catastro_asset_urls(html.gsub(/\?v=[a-f0-9]{64}/, ''), ROOT) }
    assert_raises(RuntimeError) { SiteHealth.catastro_asset_urls(html.sub(/\?v=[a-f0-9]{64}/, '?v=old'), ROOT) }
    assert_raises(RuntimeError) { SiteHealth.catastro_asset_urls(html + '<script src="app.js"></script>', ROOT) }
    Dir.mktmpdir do |dir|
      FileUtils.mkdir_p(File.join(dir, 'catastro_sii_brecha'))
      %w[style.css app.js].each { |asset| FileUtils.cp(File.join(ROOT, 'catastro_sii_brecha', asset), File.join(dir, 'catastro_sii_brecha', asset)) }
      asset = File.join(dir, 'catastro_sii_brecha/app.js')
      original = File.binread(asset)
      File.binwrite(asset, original + "\n// changed\n")
      assert_raises(RuntimeError) { SiteHealth.catastro_asset_urls(html, dir) }
      File.binwrite(asset, original)
      assert_equal 2, SiteHealth.catastro_asset_urls(html, dir).length
    end
  end

  # difusion/ es solo local: se prueba con y sin la carpeta sobre una raíz propia,
  # para que el resultado no dependa de la máquina.
  def source_checks(with_difusion:)
    Dir.mktmpdir do |dir|
      site = File.join(dir, 'site')
      FileUtils.mkdir_p(site)
      Dir.children(ROOT).each do |entry|
        next if entry == 'difusion'
        File.symlink(File.join(ROOT, entry), File.join(site, entry))
      end
      FileUtils.mkdir_p(File.join(site, 'difusion/paquetes')) if with_difusion
      stub = <<~'SH'
        #!/bin/sh
        exit 0
      SH
      %w[git ruby python3].each do |name|
        path = File.join(dir, name)
        File.write(path, stub)
        FileUtils.chmod(0o755, path)
      end
      report = File.join(dir, 'report.json')
      env = { 'PATH' => "#{dir}:/usr/bin:/bin" }
      output, status = Open3.capture2e(env, RbConfig.ruby, File.join(ROOT, 'scripts/verify_site_health.rb'),
                                      '--profile', 'source', '--root', site, '--report', report)
      assert status.success?, output
      yield JSON.parse(File.read(report)).fetch('checks').to_h { |check| [check.fetch('id'), check] }, site
    end
  end

  def test_source_profile_marks_diffusion_as_not_applicable_without_local_folder
    source_checks(with_difusion: false) do |checks, _site|
      %w[diffusion-coherence diffusion-coherence-legacy thesis-historical-diffusion test-thesis-historical-diffusion].each do |id|
        assert_equal 'NO_APLICA', checks.fetch(id).fetch('status')
      end
      assert_equal 'PASS', checks.fetch('distribution-policy').fetch('status')
    end
  end

  def test_source_profile_runs_declared_and_legacy_diffusion_scopes
    source_checks(with_difusion: true) do |checks, site|
      assert_equal ['ruby', 'scripts/verify_difusion_coherente.rb', '--all-declared', '--root', site],
                   checks.fetch('diffusion-coherence').fetch('command')
      assert_equal ['ruby', 'scripts/verify_difusion_coherente.rb',
                    'multiagente-penta-agent-memoria-gobernada-poc', '--root', site],
                   checks.fetch('diffusion-coherence-legacy').fetch('command')
      assert_equal ['python3', 'scripts/verify_thesis_historical_diffusion.py'],
                   checks.fetch('thesis-historical-diffusion').fetch('command')
      assert_equal ['ruby', 'scripts/verify_thesis_post4.rb'],
                   checks.fetch('post4-scientific-editorial').fetch('command')
      assert_equal ['ruby', 'tests/test_verify_thesis_post4.rb'],
                   checks.fetch('test-post4-scientific-editorial').fetch('command')
      assert_equal ['ruby', 'tests/test_verify_thesis_post4_browser.rb'],
                   checks.fetch('test-post4-browser-contract').fetch('command')
    end
  end
end
