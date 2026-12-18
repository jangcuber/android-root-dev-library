package dev.ardl.android.shell;

// Runs inside the Shizuku UserService process (uid 2000 shell, or 0 if Shizuku runs as root).
interface IShellService {
    // returns exit code; stdout/stderr lines are written to out/err
    int exec(in String[] commands, out List<String> stdout, out List<String> stderr) = 1;
    void destroy() = 16777114; // reserved transaction code Shizuku calls on unbind
}
