# ai-programming-test
성적 CSV 읽기
무엇을 하나요
성적 CSV에서 이름과 0~100점 사이의 정수 점수를 읽어 유효한 행과 건너뛴 행의 이유를 기록합니다. 이름이 같은 행도 각각 보관합니다.
왜 만들었나요
성적 CSV 파일에 빈 점수나 범위를 벗어난 점수가 섞여 있어도 나머지 성적을 계속 읽을 수 있도록 만들었습니다. 잘못된 행은 줄 번호와 이유를 따로 기록해 나중에 쉽게 확인할 수 있게 했습니다. 어떻게 쓰나요
Python이 설치된 상태에서 저장소 폴더를 열고 실행합니다.
py load_scores.py scores.csv
예제 파일을 실행하면 유효한 행 5개와 건너뛴 행 5개가 출력됩니다.
어떻게 테스트하나요
![pytest 실행 결과](pytest-result.png)
py -m pip install pytest pytest-cov
py -m pytest -q test_load_scores.py
py -m pytest -q --cov=load_scores --cov-report=term-missing test_load_scores.py
테스트 18개가 통과했습니다. 줄 커버리지는 80%이며, 실행되지 않은 77~86줄은 터미널에서 프로그램을 직접 실행할 때 사용하는 코드입니다.
<!-- 본인이 실행한 pytest 결과 화면을 여기에 붙이세요. -->파일 구성
파일	역할
load_scores.py	CSV를 읽어 유효한 성적과 건너뛴 행을 반환합니다.
scores.csv	프로그램 실행과 정상 파일 테스트에 쓰는 예제입니다.
test_load_scores.py	정상 입력, 예외, 점수 경계값을 확인합니다.


만든 사람과 AI 사용
- 만든 사람: 김택운
- AI 사용: pytest 테스트 초안 작성, 실패 원인 확인, README 초안 작성에 ChatGPT를 사용했습니다.
- 직접 확인한 내용: VS Code에서 테스트를 실행하고, 수정 전후의 결과를 확인했습니다.
라이선스
MIT License. 자세한 내용은 LICENSE를 참고하세요.
## 12주차 데이터

수업에서 배포한 `week12/scores_2026.csv`를 사용했다. 원본은 114행이며,
학번, 이름, 반, 과목, 점수의 5개 열로 구성된다.
빈 점수를 0점으로 채우면 반별 평균이 낮아질 수 있어 해당 행을 삭제했다.
`week12/mini.csv`는 손계산 결과와 코드 결과를 비교하는 데 사용했다.