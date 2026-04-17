from .jules import JulesHandler
from .prompts import get_gap_analysis_prompt, get_exercise_generation_prompt, get_interactive_exercise_prompt

# import logging
# import http.client as http_client
# http_client.HTTPConnection.debuglevel = 1

# # You must initialize logging, otherwise you'll not see debug output.
# logging.basicConfig()
# logging.getLogger().setLevel(logging.DEBUG)
# requests_log = logging.getLogger("requests.packages.urllib3")
# requests_log.setLevel(logging.DEBUG)
# requests_log.propagate = True

jules_handler = JulesHandler()

# try:
#     jules_handler.get_tokens(settings.JULES_AUTHORIZATION_CODE)
# except Exception as e:
#     print(e)
# if not jules_handler.is_authenticated():

try:
    if not jules_handler.is_authenticated():
        jules_handler.get_refreshed_token()
except Exception as e:
    print("Authentication Error", e)

__all__ = ["jules_handler", "get_gap_analysis_prompt", "get_exercise_generation_prompt", "get_interactive_exercise_prompt"]
