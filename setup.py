from setuptools import find_packages, setup

with open("README.md", encoding="utf-8") as f:
    long_description = f.read()

setup(
    name="klaviyo-api",
    version="26.0.0b4",
    description="Klaviyo Python SDK",
    long_description=long_description,
    long_description_content_type="text/markdown",
    author="Klaviyo Developer Experience Team",
    author_email="developers@klaviyo.com",
    url="https://github.com/klaviyo/klaviyo-api-python",
    project_urls={"API Docs": "https://developers.klaviyo.com/en/reference/api_overview"},
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    license_files=["LICENSE"],
    python_requires=">=3.11",
    # `openapi_client` is the bundled legacy SDK's generated package.
    packages=find_packages(include=["klaviyo_api*", "openapi_client*"]),
    # PEP 561: tells type checkers the installed package ships its types.
    # The `.pyi` files type the bundled legacy SDK's modules as `Any`.
    package_data={"klaviyo_api": ["py.typed", "*.pyi"], "openapi_client": ["py.typed"]},
    install_requires=[
        # <1: httpx 1.0 (pre-releases so far, which `pip install --pre`
        # picks) removes names this SDK uses, such as `httpx.ConnectError`.
        "httpx>=0.27,<1",
        # 2.5.2: older 2.x versions fail on the generated models'
        # discriminated unions.
        "pydantic>=2.5.2",
        # 4.12: `TypeVar(default=...)` (PEP 696), which the clients'
        # `dict_responses` typing uses.
        "typing_extensions>=4.12",
        # The bundled legacy SDK's, at its 25.0.0 minimums. (25.0.0 also
        # listed aenum and setuptools, which its code never imports.)
        "urllib3>=1.25.3",
        "python_dateutil>=2.5.3",
    ],
    extras_require={
        "dev": [
            "pytest>=8",
            "pytest-asyncio>=0.23",
            # 1.11: TypeVar defaults.
            "mypy>=1.11",
            "datamodel-code-generator>=0.25",
        ],
    },
)
