from rest_framework.views import APIView
from rest_framework.response import Response
from apps.identity.authentication import JWTAuthentication
from apps.access_control.permissions import RBACPermission


class DocumentsAPIView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [RBACPermission]

    resource = "documents"

    def get(self, request):
        data = [
            {"id": 1, "title": "Quarterly Report", "status": "approved"},
            {"id": 2, "title": "Contract #50", "status": "draft"},
        ]
        return Response(data, status=200)

    def post(self, request):
        return Response({"message": "Document successfully created"}, status=201)


class ApproveDocumentAPIView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [RBACPermission]

    resource = "documents"
    action_map = {"POST": "APPROVE"}

    def post(self, request, doc_id):
        return Response({"message": f"Document {doc_id} approved"}, status=200)
