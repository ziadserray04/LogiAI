from importlib.metadata import entry_points, version


def test_package_installe():
    assert version("logiai")


def test_commande_declaree():
    noms = {e.name for e in entry_points(group="console_scripts")}
    assert "logiai-predict" in noms


def test_cli_fichier_absent(capsys):
    from logiai.cli import main

    code = main(["fichier_inexistant.json"])
    captured = capsys.readouterr()

    assert code == 1
    assert "Fichier introuvable" in captured.err
