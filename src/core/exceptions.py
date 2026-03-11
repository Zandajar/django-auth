from rest_framework.views import exception_handler
from rest_framework.response import Response
from rest_framework import status


def global_exception_handler(exc, context):
    response = exception_handler(exc, context)

    if response is not None:
        error_message = response.data.get("detail", response.data)
        response.data = {
            "success": False,
            "error": error_message,
            "status_code": response.status_code,
        }
    elif isinstance(exc, ValueError):
        return Response(
            {
                "success": False,
                "error": str(exc),
                "status_code": status.HTTP_400_BAD_REQUEST,
            },
            status=status.HTTP_400_BAD_REQUEST,
        )
    else:
        return Response(
            {
                "success": False,
                "error": "Internal Server Error",
                "details": str(exc),
                "status_code": status.HTTP_500_INTERNAL_SERVER_ERROR,
            },
            status=status.HTTP_500_INTERNAL_SERVER_ERROR,
        )

    return response
