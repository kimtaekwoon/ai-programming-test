import pandas as pd


def 정제(df):
    df = df.copy()
    print("시작", len(df))

    # 점수가 비어 있는 행을 삭제합니다.
    df = df.dropna(subset=["점수"])
    print("빈 칸 제거", len(df))

    # 모든 열의 값이 같은 행은 하나만 남깁니다.
    df = df.drop_duplicates()
    print("중복 제거", len(df))

    # 반과 과목 이름의 앞뒤 공백을 없앱니다.
    df["반"] = df["반"].str.strip()
    df["과목"] = df["과목"].str.strip()
    print("공백 제거", len(df))

    # 0점부터 100점까지의 점수만 남깁니다.
    df = df[df["점수"].between(0, 100)]
    print("범위 밖 제거", len(df))

    return df


def 반별평균(df):
    return df.groupby("반")["점수"].mean().round(2)


if __name__ == "__main__":
    원본 = pd.read_csv("scores_2026.csv")
    결과 = 정제(원본)

    # ① 필터링
    수학 = 결과[결과["과목"] == "수학"]
    print("수학 기록 수", len(수학))

    # ② 그룹화
    print("\n반별 평균")
    print(반별평균(결과))

    print("\n과목별·반별 평균")
    print(결과.groupby(["과목", "반"])["점수"].mean().round(2))

    # ③ 통계
    반별점수 = 결과.groupby("반")["점수"]
    print("\n반별 개수·평균·중앙값·최댓값")
    print(반별점수.agg(["count", "mean", "median", "max"]).round(2))

    # 결과 검증
    print("\n반별 합계의 합과 전체 합계", 반별점수.sum().sum(), 결과["점수"].sum())
    print("반별 개수의 합과 전체 행 수", 반별점수.count().sum(), len(결과))

    수학1반 = 수학.loc[수학["반"] == "1반", "점수"]
    print("1반 수학 점수", 수학1반.tolist())