# Mutation testing tools

A mutation tool changes your code in small ways and reports each change no test noticed. Use the
one the project already has, with the project's own command. Options change between versions: check
the installed tool's `--help`. Last checked against each tool's docs in December 2026.

Each line gives the command, then how to limit it to a change.

- **JavaScript, TypeScript**, [StrykerJS](https://stryker-mutator.io/docs/stryker-js/configuration/): `npx stryker run`; `--mutate <files or line ranges>`; `--incremental` reuses earlier results
- **C#**, [Stryker.NET](https://stryker-mutator.io/docs/stryker-net/configuration/): `dotnet stryker`; `--since:<committish>`
- **Scala**, [Stryker4s](https://stryker-mutator.io/docs/stryker4s/getting-started/): `sbt stryker`; `--mutate <globs>`
- **Java, Kotlin**, [PIT](https://pitest.org/quickstart/maven/): `mvn test-compile org.pitest:pitest-maven:mutationCoverage`; `-DtargetClasses=<classes>`
- **Python**, [mutmut](https://github.com/boxed/mutmut): `mutmut run`; `mutmut run "my_module*"`
- **Rust**, [cargo-mutants](https://mutants.rs/in-diff.html): `cargo mutants`; `--in-diff <file holding a git diff>`
- **Go**, [Gremlins](https://gremlins.dev/latest/usage/commands/unleash/): `gremlins unleash`; `--diff <base>`
- **Ruby**, [mutant](https://github.com/mbj/mutant) (commercial use needs a paid license): `mutant run`; `--since <ref>`
- **PHP**, [Infection](https://infection.github.io/guide/command-line-options.html): `infection`; `--git-diff-lines --git-diff-base=<ref>`
- **Swift**, [Muter](https://github.com/muter-mutation-testing/muter): `muter`; `--files-to-mutate <globs>`
- **C, C++ (Clang)**, [Mull](https://mull-project.com/): `mull-runner <test binary>`, built with its compiler plugin; `gitDiffRef: <ref>` in its config
- **Dart**, [mutation_test](https://pub.dev/packages/mutation_test): `dart run mutation_test`; the files as arguments

For any other language, shell, SQL, templates and config, break the line by hand.

## Reading the result

- **Survived**: a test ran the line and noticed nothing. Add or sharpen a test.
- **No coverage**: no test ran the line. Decide whether it is a behavior that needs one.
- **Timed out**: usually counts as caught (the change made a loop endless).
- **Equivalent**: the change can't be observed (a reordered pure check, a log message). Explain it
  in one line; don't write a test of internals to kill it.

A full run is slow. Mutate what the change touched, and leave the whole project to a scheduled job.
A run limited to a diff misses an old line that your change made untested, so think about callers
too.
