# Think Python, 3rd edition

Jupyter notebooks and other material for the 3rd edition of *Think Python: How to Think Like a Computer Scientist*

by Allen B. Downey

You can order print and electronic versions of *Think Python 3e* from 
[Bookshop.org](https://bookshop.org/a/98697/9781098155438) and
[Amazon](https://www.amazon.com/_/dp/1098155432?smid=ATVPDKIKX0DER&_encoding=UTF8&tag=greenteapre01-20&linkCode=ur2&linkId=e2a529f94920295d27ec8a06e757dc7c&camp=1789&creative=9325).

[Read the book online](https://allendowney.github.io/ThinkPython/), with links to run each chapter on Colab.

The home page for the book is at [Green Tea Press](http://thinkpython.com).

## Quizzes for instructors

A multiple-choice quiz for each chapter, and a summative quiz for the whole book, ready to import into Canvas, Moodle or Brightspace: see [`quizzes/`](quizzes/).

## Translations

- Brazilian Portuguese: [*Pense em Python*](https://github.com/alexander-stack1/ThinkPython), an educational translation by alexander-stack1.

## 한국어 웹판 수정과 배포

장별 제목, 본문, 그림 설명은 `think-python-3e-ko/soln/`에서 수정해 검증하고 병합한다.
이 저장소의 [배포 워크플로](.github/workflows/deploy-cloudflare.yml)에서 원고 저장소의
`ref`를 해당 커밋으로 갱신한다. 장 소개가 달라졌으면 [검색 설명](jb/descriptions.yml)도
함께 수정한다. 첫 화면과 부록의 검색 설명은 각 Markdown 파일의 머리말에서 관리한다.

두 저장소를 같은 상위 디렉터리에 두고 워크플로와 같은 Python 환경에서
`bash jb/build.sh`를 실행하면 원고 복사부터 전체 빌드와 SEO 검사까지 수행한다.
출판 설정은 `jb/_config.yml`, 공통 Google Tag Manager 태그는 `jb/_templates/layout.html`에서
관리한다. 운영 도메인에서만 기존 도메인 공용 컨테이너가 GA4를 로드한다.
PR 검사를 통과하고 `korean`에 병합하면 GitHub Actions가 검증된 HTML을 Cloudflare Pages에 게시한다.
