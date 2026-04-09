## 1. 강의 목표
> 🛠️ LangChain과 LangGraph를 활용한 AI 에이전트 개발 역량을 단계적으로 습득하며, 실제 문제 해결에 적용할 수 있는 기술력을 갖추는 것을 목표로 합니다.
***

## 2. 기본 역량
> 본 강의는 다음 항목에 대한 기초 지식이 필요합니다.

#### - PYTHON([점프투파이썬](https://wikidocs.net/book/1))
#### - RAG(Retrieval-Augmented Generation)([비투엔_내부교육자료](./prereading/RAG.pdf))
#### - jupyter notebook
[https://wikidocs.net/137155](https://wikidocs.net/137155)  
[https://dojang.io](https://dojang.io/mod/page/view.php?id=2457)  
[https://blog.firstpenguine.school/109](https://blog.firstpenguine.school/109)
***

## 3. 강의 목차

1. 데이터 로드 ([load](./lecture/1_load.ipynb))
2. 분할 ([chunk](./lecture/2_chunk.ipynb))
3. 임베딩 ([embed](./lecture/3_embed.ipynb))
4. 벡터 데이터베이스 ([store](./lecture/4_store.ipynb))
5. 검색 ([retrieve](./lecture/5_retrieve.ipynb))
6. 프롬프트 엔지니어링 ([prompt](./lecture/6_prompt.ipynb))
7. 랭체인 ([langchain](./lecture/7_langchain.ipynb))
8. 랭그래프 ([langgraph](./lecture/8_langgraph.ipynb))
9. 시나리오 기반 예제([scenario](./lecture/9_scenario.ipynb))

***

## 4. 실습 준비   

1. git clone 
#####
```text
git clone http://192.168.1.230:8001/iit/b2en-ai-agent-lecture.git
```
2. [python-3.11.9](https://www.python.org/ftp/python/3.11.9/python-3.11.9-amd64.exe) 설치 
3. 가상환경 생성 및 requirements.txt 설치 
```text
> cd b2en-ai-agent-lecture
> python -m venv venv
> python --version
> .\venv\Script\activate
> (venv) pip install -r .\requirements.txt
> (venv) pip install notebook
> (venv) pip install ipywidgets==8.1.7
```
4. lecture 폴더로 이동한 뒤 jupyter notebook 구동
```text
> (venv) cd lecture
> (venv) jupyter notebook
``` 
<img src="./lecture/images/jupyter_01.png" width="800">



***

## 5.참고 자료   
- https://wikidocs.net/book/14314
- https://wikidocs.net/233781
- https://wikidocs.net/231230
- https://github.com/ychoi-kr/llm-agent
- https://github.com/teddylee777/langchain-kr
