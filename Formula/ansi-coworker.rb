class AnsiCoworker < Formula
  desc "Run an asynchronous AI coworker for Linear and GitHub"
  homepage "https://github.com/rlouf/ansi-coworker"
  url "https://github.com/rlouf/ansi-coworker/releases/download/v0.2.1/ansi-coworker-0.2.1-aarch64-apple-darwin.tar.gz"
  sha256 "296d4acd869e485fe78dc2b8807d99a862e12aa96ee9079929c0b2ed04f1b86b"
  license "Apache-2.0"

  depends_on arch: :arm64
  depends_on :macos
  depends_on "vfkit"

  def install
    # Keep the interpreter, pinned ansi host and policy helpers out of PATH.
    libexec.install "bin", "python"
    bin.write_exec_script libexec/"bin/ansi-coworker"
  end

  def caveats
    <<~EOS
      Run ansi-coworker to set up or manage your agent.
      Stop the agent before upgrading, then run ansi-coworker start.
      Stopping a temporary Cloudflare tunnel expires its address.
      Use the dashboard to renew it and update the app URLs.
    EOS
  end

  test do
    assert_equal "ansi-coworker #{version}", shell_output("#{bin}/ansi-coworker --version").strip
    assert_match "--github", shell_output("#{bin}/ansi-coworker setup --help")
    assert_equal ["ansi-coworker"], bin.children.map { |path| path.basename.to_s }
    system libexec/"python/bin/python3", "-IB", "-c", <<~PYTHON
      from ansi_coworker.install import Installation
      target = Installation()
      target.binaries()
      target.inspect()
    PYTHON
  end
end
