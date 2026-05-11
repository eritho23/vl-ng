{pkgs ? import <nixpkgs> {}}:
pkgs.mkShell {
	packages = with pkgs; [python3 helix python3Packages.jedi-language-server black];
}
