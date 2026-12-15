{
  description = "fez-distill: training data for a small model that changes FEZ patches by voice, made by a large open model and checked by FEZ";

  inputs = {
    # fez-xr has FEZ by voice: the patch writer, its prompt, fez-play (which tries changes on a real FEZ) and the cases that
    # test it. Everything here is built on those, never on copies, so that what the small model learns is what the headset
    # asks. FEZ and nixpkgs come through fez-xr's own pins: `nix flake update fez-xr` moves all three together.
    fez-xr.url = "github:nuketownada/fez-xr";
    nixpkgs.follows = "fez-xr/nixpkgs";
  };

  outputs = { self, nixpkgs, fez-xr }:
    let
      systems = [ "x86_64-linux" ];
      forAll = f: nixpkgs.lib.genAttrs systems (system: f nixpkgs.legacyPackages.${system} system);
      fez-src = fez-xr.inputs.fez-src;

      # Python with Anthropic's SDK: every model is asked through an Anthropic-style API (OpenRouter's, for the open ones).
      python = pkgs: pkgs.python3.withPackages (ps: [ ps.anthropic ]);

      # What the code here finds in its environment: fez-xr's blocks/ (patchwriter.py, cases.py) on Python's path, fez-play,
      # FEZ's manual, and which FEZ it is, which goes into every dataset.
      environment = system: {
        PYTHONPATH = "${fez-xr}/blocks";
        FEZ_PLAY = "${fez-xr.packages.${system}.fez-play}/bin/fez-play";
        FEZ_MANUAL = "${fez-src}/docs/manual.html";
        FEZ_REV = fez-src.rev;
        FEZ_XR_REV = fez-xr.rev or "dirty";
      };
    in {
      devShells = forAll (pkgs: system: {
        default = pkgs.mkShell ({ packages = [ (python pkgs) ]; } // environment system);
      });

      # `nix flake check`: the tests, with no model asked.
      checks = forAll (pkgs: system: {
        tests = pkgs.runCommand "fez-distill-tests" (environment system) ''
          cd ${./.}
          export PYTHONDONTWRITEBYTECODE=1
          for t in distill/test_*.py; do ${python pkgs}/bin/python3 "$t"; done
          touch $out
        '';
      });
    };
}
