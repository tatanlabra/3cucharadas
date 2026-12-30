#!/usr/bin/env ruby
# frozen_string_literal: true

require 'minitest/autorun'
require 'open3'
require 'rbconfig'
require 'tmpdir'
require 'fileutils'
require_relative '../scripts/ci_detect_extra_builds'

class CiDetectExtraBuildsTest < Minitest::Test
  ROOT = File.expand_path('..', __dir__)
  SCRIPT = File.join(ROOT, 'scripts/ci_detect_extra_builds.rb')
  NOW = Time.utc(2026, 12, 30, 15, 0, 0)

  def write_doc(root, rel, content)
    full = File.join(root, rel)
    FileUtils.mkdir_p(File.dirname(full))
    File.write(full, content)
  end

  def test_empty_or_past_only_skips_both
    Dir.mktmpdir do |dir|
      write_doc(dir, '_posts/2026-12-28-past.md', "---\ntitle: Past\ndate: 2026-12-28 10:00:00 -0300\n---\nBody\n")
      write_doc(dir, '_drafts/retired.md', "---\ntitle: Retired\npublished: false\n---\nBody\n")

      res = CiExtraBuilds.inspect_root(dir, now: NOW)
      refute res[:run_future]
      refute res[:run_drafts]
      assert_empty res[:future_posts]
      assert_empty res[:publishable_drafts]
      assert_empty res[:parse_errors]
    end
  end

  def test_future_post_triggers_future_only
    Dir.mktmpdir do |dir|
      write_doc(dir, '_posts/2027-01-02-upcoming.md', "---\ntitle: Upcoming\ndate: 2027-01-02 09:00:00 -0300\n---\nBody\n")
      write_doc(dir, '_posts/2027-01-03-unpublished.md', "---\ntitle: Hidden\npublished: false\ndate: 2027-01-03 09:00:00 -0300\n---\nBody\n")

      res = CiExtraBuilds.inspect_root(dir, now: NOW)
      assert res[:run_future]
      refute res[:run_drafts]
      assert_equal ['_posts/2027-01-02-upcoming.md'], res[:future_posts]
    end
  end

  def test_publishable_draft_triggers_drafts_only
    Dir.mktmpdir do |dir|
      write_doc(dir, '_posts/2026-12-01-past.md', "---\ntitle: Past\n---\nBody\n")
      write_doc(dir, '_drafts/work-in-progress.md', "---\ntitle: WIP\n---\nBody\n")

      res = CiExtraBuilds.inspect_root(dir, now: NOW)
      refute res[:run_future]
      assert res[:run_drafts]
      assert_equal ['_drafts/work-in-progress.md'], res[:publishable_drafts]
    end
  end

  def test_both_future_and_draft_trigger_both
    Dir.mktmpdir do |dir|
      write_doc(dir, '_posts/2027-02-01-next.md', "---\ntitle: Next\n---\nBody\n")
      write_doc(dir, '_drafts/wip.md', "---\ntitle: WIP\n---\nBody\n")

      res = CiExtraBuilds.inspect_root(dir, now: NOW)
      assert res[:run_future]
      assert res[:run_drafts]
    end
  end

  def test_malformed_front_matter_fails_closed_to_run
    Dir.mktmpdir do |dir|
      write_doc(dir, '_posts/2026-12-01-broken.md', "---\ntitle: [unclosed\n---\nBody\n")
      write_doc(dir, '_drafts/broken-draft.md', "---\ntitle: [unclosed\n---\nBody\n")

      res = CiExtraBuilds.inspect_root(dir, now: NOW)
      assert res[:run_future]
      assert res[:run_drafts]
      assert_equal 2, res[:parse_errors].length
    end
  end

  def test_cli_outputs_run_and_skip_cleanly
    Dir.mktmpdir do |dir|
      write_doc(dir, '_posts/2026-12-20-past.md', "---\ntitle: Past\n---\nBody\n")
      out_f, _err_f, st_f = Open3.capture3(RbConfig.ruby, SCRIPT, '--root', dir, '--now', NOW.iso8601, '--check', 'future')
      assert st_f.success?
      assert_equal 'SKIP', out_f.strip

      write_doc(dir, '_drafts/live.md', "---\ntitle: Live Draft\n---\nBody\n")
      out_d, _err_d, st_d = Open3.capture3(RbConfig.ruby, SCRIPT, '--root', dir, '--now', NOW.iso8601, '--check', 'drafts')
      assert st_d.success?
      assert_equal 'RUN', out_d.strip
    end
  end

  def test_mixed_retired_and_live_drafts_only_flags_publishable
    Dir.mktmpdir do |dir|
      write_doc(dir, '_posts/2026-12-28-published.md', "---\ntitle: Published\ndate: 2026-12-28 10:00:00 -0300\n---\nBody\n")
      write_doc(dir, '_drafts/retired-en.md', "---\ntitle: Retired EN\npublished: false\n---\nBody\n")
      write_doc(dir, '_drafts/retired-es.md', "---\ntitle: Retired ES\npublished: false\n---\nBody\n")

      res_none = CiExtraBuilds.inspect_root(dir, now: NOW)
      refute res_none[:run_future]
      refute res_none[:run_drafts]

      write_doc(dir, '_drafts/live-draft.md', "---\ntitle: Live Draft\ndate: 2026-12-29 22:00:00 -0300\n---\nBody\n")
      res_live = CiExtraBuilds.inspect_root(dir, now: NOW)
      refute res_live[:run_future]
      assert res_live[:run_drafts]
      assert_equal ['_drafts/live-draft.md'], res_live[:publishable_drafts]
    end
  end
end
