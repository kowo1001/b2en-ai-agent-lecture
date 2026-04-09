import base64
import hashlib
import hmac
import http
import http.client
import json
import time
from typing import List, Dict, Any, Optional, Callable

from langchain_core.documents import Document
from langchain_core.runnables import Runnable, RunnableConfig


class HypergloryRetriever(Runnable):
    def __init__(
        self,
        core_ip: str,
        core_port: int,
        endpoint: str,
        access_key: str,
        secret_key: str,
        limit: int = 3,
        plcy_group_ids: list = None,
        # invoke의 결과 가공을 위한 로직을 외부에서 설정 할 수 있도록
        doc_builder: Callable[[dict], Document] = None,
    ):
        self.core_ip = core_ip
        self.core_port = core_port
        self.endpoint = endpoint
        self.access_key = access_key
        self.secret_key = secret_key
        self.limit = limit
        self.plcy_group_ids = plcy_group_ids or []
        # 기본 결과 가공 로직
        self.doc_builder = doc_builder or (lambda item: Document(
            page_content=item.get("plain_cn", ""),
            metadata=item
        ))

    def _generate_headers(self, http_method: str, uri: str) -> Dict[str, str]:
        timestamp = str(int(time.time() * 1000))
        canonical_request = f"{http_method};{uri};{timestamp}"
        signature = hmac.new(
            self.secret_key.encode("utf-8"),
            canonical_request.encode("utf-8"),
            hashlib.sha256,
        ).digest()
        encoded_signature = base64.urlsafe_b64encode(signature).decode("utf-8")

        return {
            "Content-Type": "application/json",
            "Authorization": encoded_signature,
            "hg-Access-Key": self.access_key,
            "hg-timestamp": timestamp,
        }

    def _retrieve_data(self, query: str) -> List[Dict[str, Any]]:
        http_method = "POST"
        uri = self.endpoint
        headers = self._generate_headers(http_method, uri)

        body = {
            "query": query,
            "limit": self.limit,
            "plcy_group_ids": self.plcy_group_ids
        }

        conn = http.client.HTTPConnection(self.core_ip, int(self.core_port))
        conn.request(http_method, uri, body=json.dumps(body), headers=headers)
        response = conn.getresponse()

        if response.status != 200:
            raise RuntimeError(f"HTTP error {response.status}")

        chatDataJson = response.read().decode()
        conn.close()

        return json.loads(chatDataJson).get("data", [])

    def invoke(self, _input: Any, config: Optional[RunnableConfig] = None, **kwargs) -> List[Document]:
        query = _input  # input은 str이 들어올 것으로 가정
        rag_result = self._retrieve_data(query)
        return [self.doc_builder(item) for item in rag_result]
