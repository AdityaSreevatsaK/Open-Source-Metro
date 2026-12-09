"""Fixed-host transport: never forward credentials through HTTP redirects."""
from urllib.request import HTTPRedirectHandler, build_opener


class RejectRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def no_redirect_open(request, *, timeout):
    return build_opener(RejectRedirect()).open(request, timeout=timeout)
