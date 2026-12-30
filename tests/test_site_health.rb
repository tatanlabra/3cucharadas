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

  def test_release_pipeline_status_requires_pages_and_explains_validate_meta
    pipelines = [{ 'web_url' => 'https://gitlab.com/tatanlabra/3cucharadas/-/pipelines/1' }]
    assert_equal ['PASS', pipelines.first['web_url']],
                 SiteHealth.release_pipeline_status(pipelines, [{ 'name' => 'pages', 'status' => 'success' }])

    meta_status, meta_detail = SiteHealth.release_pipeline_status(
      pipelines, [{ 'name' => 'validate_meta', 'status' => 'success' }]
    )
    assert_equal 'FAIL', meta_status
    assert_includes meta_detail, 'validate_meta'
    assert_includes meta_detail, 'no Pages deployment'

    fail_status, _ = SiteHealth.release_pipeline_status(
      pipelines, [{ 'name' => 'pages', 'status' => 'failed' }]
    )
    assert_equal 'FAIL', fail_status
  end

  def test_source_profile_parallel_matches_sequential_and_fails_closed
    Dir.mktmpdir do |dir|
      site = File.join(dir, 'site')
      FileUtils.mkdir_p(site)
      Dir.children(ROOT).each do |entry|
        next if entry == 'difusion'
        File.symlink(File.join(ROOT, entry), File.join(site, entry))
      end
      stub = "#!/bin/sh\nexit 0\n"
      %w[git ruby python3].each do |name|
        path = File.join(dir, name)
        File.write(path, stub)
        FileUtils.chmod(0o755, path)
      end

      report_seq = File.join(dir, 'seq.json')
      report_par = File.join(dir, 'par.json')
      out1, st1 = Open3.capture2e({ 'PATH' => "#{dir}:/usr/bin:/bin", 'SITE_HEALTH_JOBS' => '1' },
                                  RbConfig.ruby, File.join(ROOT, 'scripts/verify_site_health.rb'),
                                  '--profile', 'source', '--root', site, '--report', report_seq)
      out4, st4 = Open3.capture2e({ 'PATH' => "#{dir}:/usr/bin:/bin", 'SITE_HEALTH_JOBS' => '4' },
                                  RbConfig.ruby, File.join(ROOT, 'scripts/verify_site_health.rb'),
                                  '--profile', 'source', '--root', site, '--report', report_par)
      assert st1.success?, out1
      assert st4.success?, out4

      seq = JSON.parse(File.read(report_seq)).fetch('checks').map { |c| [c['id'], c['status']] }
      par = JSON.parse(File.read(report_par)).fetch('checks').map { |c| [c['id'], c['status']] }
      assert_equal seq, par

      # Fail-closed in parallel mode: inject a failure in one ruby test
      fail_ruby = <<~'SH'
        #!/bin/sh
        case "$*" in
          *test_ai_disclosure.rb*) exit 1 ;;
          *) exit 0 ;;
        esac
      SH
      File.write(File.join(dir, 'ruby'), fail_ruby)
      FileUtils.chmod(0o755, File.join(dir, 'ruby'))
      report_fail = File.join(dir, 'fail.json')
      _out_f, st_f = Open3.capture2e({ 'PATH' => "#{dir}:/usr/bin:/bin", 'SITE_HEALTH_JOBS' => '4' },
                                     RbConfig.ruby, File.join(ROOT, 'scripts/verify_site_health.rb'),
                                     '--profile', 'source', '--root', site, '--report', report_fail)
      refute st_f.success?, 'Parallel verify_site_health must fail closed when a subcheck fails'
      fail_report = JSON.parse(File.read(report_fail))
      assert_equal 'FAIL', fail_report.fetch('status')
      failed_ids = fail_report.fetch('checks').select { |c| c['status'] == 'FAIL' }.map { |c| c['id'] }
      assert_equal ['test-ai_disclosure'], failed_ids
    end
  end

  def test_gitlab_ci_site_changes_covers_all_tracked_paths_and_excludes_distribucion_only
    ci = YAML.safe_load_file(File.join(ROOT, '.gitlab-ci.yml'), aliases: true)
    site_patterns = ci.fetch('.site_changes')
    assert_operator site_patterns.length, :<=, 50, 'GitLab rules:changes supports max 50 patterns per rule'

    match_any = lambda do |rel|
      site_patterns.any? do |pattern|
        if pattern.end_with?('/**/*')
          rel.start_with?(pattern.delete_suffix('/**/*') + '/')
        else
          File.fnmatch?(pattern, rel, File::FNM_PATHNAME | File::FNM_DOTMATCH)
        end
      end
    end

    refute match_any.call('_data/distribucion.yml'), '_data/distribucion.yml must route to validate_meta, not pages'
    assert match_any.call('_posts/2026-12-30-ejemplo.md')
    assert match_any.call('_data/navigation.yml')
    assert match_any.call('_data/visuales/ejemplo.yml')

    non_site_top_level = %w[
      .agent .editorconfig .env.example .gitattributes .github .gitignore .gitleaks.toml .gitleaksignore
      DESIGN.md LICENSE README.md SECURITY.md _headers _obsoleto _vendor-src
      deploy docs font_NF.sh reports research systemd tools
    ]
    tracked, status = Open3.capture2('git', 'ls-files', '-z', chdir: ROOT)
    assert status.success?
    unclassified = tracked.split("\0").reject do |rel|
      top = rel.split('/', 2).first
      rel == '_data/distribucion.yml' || match_any.call(rel) || non_site_top_level.include?(top)
    end
    assert_empty unclassified, "Unclassified tracked files would silently bypass pages CI: #{unclassified.first(10).join(', ')}"
  end
end
