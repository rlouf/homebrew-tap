class Ansi < Formula
  desc "Run AI agents in isolated Linux workspaces with durable sessions"
  homepage "https://github.com/rlouf/ansi"
  url "https://github.com/rlouf/ansi/releases/download/v0.10.0/ansi-0.10.0-aarch64-apple-darwin.tar.gz"
  sha256 "9d7790e374fc34c2acb3a4f4998f1250620c608a7be5c07cc75776a890f5f1a0"
  license "Apache-2.0"

  depends_on arch: :arm64
  depends_on :macos
  depends_on "vfkit"

  def install
    # The frontends and runtime resolve their helpers beside the running executable.
    libexec.install "ansi", "ansi-acp", "ansi-runtime", "ansi-shell-guest"
    bin.write_exec_script libexec/"ansi", libexec/"ansi-acp"
    generate_completions_from_executable(libexec/"ansi", "completions")
  end

  def caveats
    <<~EOS
      Run `ansi doctor` to check your setup. After upgrading, finish any active
      work and run `ansi runtime restart` to use the new version.
    EOS
  end

  test do
    assert_equal "ansi #{version}", shell_output("#{bin}/ansi --version").strip
    assert_equal "ansi-acp #{version}", shell_output("#{bin}/ansi-acp --version").strip
    assert_predicate libexec/"ansi-runtime", :executable?
    assert_predicate libexec/"ansi-shell-guest", :executable?

    (testpath/"ansi.toml").write <<~TOML
      [[models]]
      name = "local"
      model = "test"
      url = "http://127.0.0.1:8080/v1/chat/completions"
      default = true
    TOML
    system bin/"ansi", "new", "agent", "reviewer", "--no-edit"
    assert_match "reviewer", shell_output("#{bin}/ansi agents")
    system bin/"ansi", "doctor"
  end
end
