import os

HOST_SERVER_AUTH = os.environ.get( "HOST_SERVER_AUTH", "http://localhost:8080")
ENVIRONMENT = os.environ.get("ENVIRONMENT", 'local')
SAML_CONFIG_GENERIC = {
    "strict": True,
    "debug": True,
    "sp": {
        "entityId": HOST_SERVER_AUTH,
        "NameIDFormat": "urn:oasis:names:tc:SAML:1.1:nameid-format:unspecified",
        "assertionConsumerService": {
            "url": F"{HOST_SERVER_AUTH}/saml/login/callback",
        },
        "x509cert": "",
        "privateKey": "",
       'attributeConsumingService': {
        'index': 0,
        'serviceName': F"Copan App: {ENVIRONMENT}",
        'requestedAttributes': [
            {'name': 'email','isRequired': True},
            {'name': 'username'},

        ]
    },


    },
    "idp": {
        "entityId": "",
        "singleSignOnService": {
            "url": "",
        },
        "singleLogoutService": {
            "url": "",
        },
        "x509cert": "",
    },

    "security": {
        "authnRequestsSigned": False,  # Indicates whether authentication requests should be signed
        "logoutRequestsSigned": False,  # Whether logout requests should be signed
        "logoutResponsesSigned": False,  # Whether logout responses should be signed
        "signMetadata": False,  # Whether metadata should be signed
        "wantMessagesSigned": False,  # Whether SAML messages should be signed
        "wantAssertionsSigned": False,  # Whether assertions should be signed
        "wantAttributeStatement":True,
        "wantAssertionsEncrypted": False,
        "wantNameIdEncrypted": False,
        "signatureAlgorithm": "rsa-sha256",  # Algorithm used for signing (e.g., rsa-sha256)
        "digestAlgorithm": "sha256",  # Algorithm used for hashing (e.g., sha256)
        'wantNameId': True,
         'encryptionMethod': {
            'Algorithm': 'http://www.w3.org/2001/04/xmlenc#aes128-cbc'
        }
    },


}