from setuptools import setup, find_packages

with open("requirements.txt") as f:
	install_requires = f.read().strip().split("\n")

# get version from __version__ variable in craft_uae/__init__.py
from craft_uae import __version__ as version

setup(
	name="craft_uae",
	version=version,
	description="UAE Regional Module",
	author="craftinteractive",
	author_email="info@craftinteractive.ae",
	packages=find_packages(),
	zip_safe=False,
	include_package_data=True,
	install_requires=install_requires
)
