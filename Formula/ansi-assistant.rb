class AnsiAssistant < Formula
  desc "Manage local Markdown agents, conversations and scheduled tasks"
  homepage "https://github.com/rlouf/ansi-assistant"
  version "0.2.0"
  license "Apache-2.0"

  on_macos do
    url "https://github.com/rlouf/ansi-assistant/releases/download/v0.2.0/ansi-assistant-0.2.0-aarch64-apple-darwin.tar.gz"
    sha256 "a8babce9e60875183166cf892c7639c75078482db164cb23b9425c6aa179404c"

    depends_on arch: :arm64
    depends_on "vfkit"
  end

  on_linux do
    on_arm do
      url "https://github.com/rlouf/ansi-assistant/releases/download/v0.2.0/ansi-assistant-0.2.0-aarch64-unknown-linux-gnu.tar.gz"
      sha256 "c9460255e161f51d94fff6708026f4672019cba42a022370c8f95c7056efff11"
    end
    on_intel do
      url "https://github.com/rlouf/ansi-assistant/releases/download/v0.2.0/ansi-assistant-0.2.0-x86_64-unknown-linux-gnu.tar.gz"
      sha256 "f62ad239b52db4392d8e117c85318c1eb9003a7cc3ef830e53b474c1ece4b502"
    end
  end

  def install
    libexec.install "bin", "python"
    bin.write_exec_script libexec/"bin/ansi-assistant"
  end

  def caveats
    <<~EOS
      Run ansi-assistant setup in the project that owns .ansi/agents.
      Linux requires KVM and QEMU. Run ansi-assistant doctor to check your host.
      Stop the live service before upgrading. Re-enable any systemd unit after upgrading.
    EOS
  end

  test do
    assert_equal "ansi-assistant #{version}", shell_output("#{bin}/ansi-assistant --version").strip
    assert_match "--always-on", shell_output("#{bin}/ansi-assistant setup --help")
    assert_match "<!doctype html>", shell_output("#{bin}/ansi-assistant export")
    assert_equal ["ansi-assistant"], bin.children.map { |path| path.basename.to_s }
    system libexec/"python/bin/python3", "-IB", "-c", "from ansi_assistant.install import find_cli; find_cli()"
  end
end
