from setuptools import setup, find_packages
setup(
    name = 'AutomationPBT-pythontrue00',
    version = '1.0',
    packages = find_packages(include = ('automationpbtpythontrue00*', )) + ['prophecy_config_instances.automationpbtpythontrue00'],
    package_dir = {'prophecy_config_instances.automationpbtpythontrue00' : 'configs/resources/automationpbtpythontrue00'},
    package_data = {'prophecy_config_instances.automationpbtpythontrue00' : ['*.json', '*.py', '*.conf']},
    description = 'workflow',
    install_requires = [
'prophecy-libs==2.1.0'],
    entry_points = {
'console_scripts' : [
'main = automationpbtpythontrue00.pipeline:main'], },
    data_files = [(".prophecy", [".prophecy/workflow.latest.json"])],
    extras_require = {
'test' : ['pytest', 'pytest-html', 'pytest-cov'], }
)
