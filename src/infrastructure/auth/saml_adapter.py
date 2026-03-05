# src/infrastructure/auth/saml_adapter.py

import logging
from typing import Optional, Dict

from onelogin.saml2.auth import OneLogin_Saml2_Auth
from onelogin.saml2.settings import OneLogin_Saml2_Settings

from domain.auth.auth_gateway import AuthGateway
from config.saml_settings import SAML_CONFIG_GENERIC  # tus settings config

logger = logging.getLogger(__name__)

def _prepare_request(request_dict):
    # Debes adaptar según cómo recibas request en FastAPI.
    # Si usas Starlette/FastAPI Request, extrae host, post_data, get_data, etc.
    return request_dict

class SamlAdapter(AuthGateway):
    def __init__(self, idp_active: Dict):
        self.idp_active = idp_active
        # Podrías copiar/ajustar el dict settings si necesitas mutarlo
        self.settings_data = SAML_CONFIG_GENERIC.copy()
        self.settings_data['idp'].update(idp_active)

    def _get_saml_auth(self, req_data: Dict) -> OneLogin_Saml2_Auth:
        settings = OneLogin_Saml2_Settings(self.settings_data)
        auth = OneLogin_Saml2_Auth(req_data, settings)
        return auth

    def validate_assertion(self, request_dict: Dict) -> Optional[Dict]:
        req = _prepare_request(request_dict)
        auth = self._get_saml_auth(req)
        auth.process_response()
        errors = auth.get_errors()
        if errors:
            logger.error("SAML assertion errors: %s", errors)
            return None
        attrs = auth.get_attributes()
        if not attrs:
            return None
        # Transforma atributos a dict plano
        result = {k: v[0] for k, v in attrs.items()}
        return result

    def get_logout_url(self, request_dict: Dict) -> Optional[str]:
        req = _prepare_request(request_dict)
        auth = self._get_saml_auth(req)
        return auth.logout()
