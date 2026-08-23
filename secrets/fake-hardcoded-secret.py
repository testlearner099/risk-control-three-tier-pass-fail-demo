# INTENTIONAL TEST FIXTURE ONLY.
# This is a non-functional fake credential used to exercise secret detection.

API_KEY = "PAC_DEMO_FAKE_NOT_A_REAL_SECRET_123456789"
DATABASE_PASSWORD = "PAC_TEST_ONLY_PASSWORD_DO_NOT_USE"

def get_demo_config():
    return {
        "api_key": API_KEY,
        "database_password": DATABASE_PASSWORD,
    }
