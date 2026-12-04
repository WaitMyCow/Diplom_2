class Codes:
    SUCCESS_CODE = 200
    CREATED_CODE = 201
    INSUFFICIENT_DATA_CODE = 400
    UNAUTHORIZED_CODE = 401
    FORBIDDEN_CODE = 403
    INTERNAL_SERVER_ERROR_CODE = 500

class JsonResponses:
    INGREDIENT_IDS_REQUIRED_RESPONSE = "Ingredient ids must be provided"
    USER_ALREADY_EXISTS_RESPONSE = "User already exists"
    REQUIRED_FIELDS_RESPONSE = "Email, password and name are required fields"
    INCORRECT_CREDENTIALS_RESPONSE = "email or password are incorrect"
    LOGOUT_SUCCESS_RESPONSE = "Successful logout"
    PASSWORD_RESET_SUCCESS_RESPONSE = "Password successfully reset"
    RESET_EMAIL_SENT_RESPONSE = "Reset email sent"
    UNAUTHORIZED_RESPONSE = "You should be authorised"
    EMAIL_ALREADY_EXISTS_RESPONSE = "User with such email already exists"

class IngredientsID:
    #Булки
    BUNS = [
        "6ae327a87e8698001b542b38",
        "6ae327a87e8698001b542b39"
        ]
    #Соусы
    SAUCES = [
        "6ae327a87e8698001b542b3f",
        "6ae327a87e8698001b542b40",
        "6ae327a87e8698001b542b41",
        "6ae327a87e8698001b542b3e"
        ]
    #Начинки
    FILLINGS = [
        "6ae327a87e8698001b542b42",
        "6ae327a87e8698001b542b43",
        "6ae327a87e8698001b542b44",
        "6ae327a87e8698001b542b45",
        "6ae327a87e8698001b542b46",
        "6ae327a87e8698001b542b3d",
        "6ae327a87e8698001b542b3a",
        "6ae327a87e8698001b542b3b",
        "6ae327a87e8698001b542b3c"
        ]

class OrderData:
    ORDER_WITHOUT_INGREDIENTS = {}
    ORDER_WITH_INVALID_HASH = {"ingredients": ["invalid_hash"]}