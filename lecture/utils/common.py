import os

from huggingface_hub import snapshot_download
from langchain_huggingface import HuggingFaceEmbeddings


def init_huggingface_embedding_model(_model_name: str, return_path: bool = False):
    """
    Hugging Face 임베딩 모델을 다운로드할 폴더 경로를 지정해, 모델을 로컬에 저장하고 재사용할 수 있도록 하는 함수
    :param _model_name: 초기화할 임베딩 모델 이름 지정
    :param return_path: 모델 경로를 리턴할것인지, 임베딩 객체를 리턴할것인지 선택
    :return:
    """
    root_path = os.path.abspath(os.path.join(os.getcwd())).replace("\\", "/")
    _model_path = f"{root_path}/model/embedding/{_model_name}"
    # 경로가 없으면 생성
    os.makedirs(_model_path, exist_ok=True)

    """모델이 없으면 Hugging Face에서 다운로드하여 저장"""
    if not os.path.exists(_model_path) or not any(fname in os.listdir(_model_path) for fname in ["pytorch_model.bin", "model.safetensors"]):
        print(f"📥 모델 파일이 없음. Hugging Face에서 다운로드 중... ({_model_name})")
        snapshot_download(repo_id=_model_name, local_dir=_model_path)
        print(f"✅ 모델 다운로드 완료: {_model_path}")

    if return_path:
        return _model_path
    else:
        # 임베딩 모델 초기화
        embeddings = HuggingFaceEmbeddings(
            model_name=_model_path,
            model_kwargs={"device": "cpu"},
            encode_kwargs={'normalize_embeddings': True}
        )
        return embeddings
