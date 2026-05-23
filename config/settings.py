from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    browserstack_user: str
    browserstack_key: str

    browserstack_url: str = "https://hub.browserstack.com/wd/hub"

    android_app: str
    android_device: str = "Google Pixel 7"
    android_os_version: str = "13.0"

    ios_app: str | None = None
    ios_device: str = "iPhone 14"
    ios_os_version: str = "16"

    platform_name: str = "android"

    project_name: str = "Wikipedia Mobile Tests"
    build_name: str = "browserstack-build"
    session_name: str = "wiki test"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


settings = Settings()