class ResponseMessage:
    CREATE_REGISTERED_USER_ERROR = 'User already exists'
    CREATE_USER_WITHOUT_REQUIRED_FIELD = 'Email, password and name are required fields'
    LOGIN_USER_WITH_INCORRECT_EMAIL_OR_PASSWORD = 'email or password are incorrect'
    CREATE_OREDER_WITHOUT_INGREDIENTS_ERROR = 'Ingredient ids must be provided'