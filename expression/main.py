from feat import Detector
from facial_expression_module import run_module


def main():
    video_path = 0 # "py-FEAT/face_v_1.mp4" # 테스트용으로 웹캠 id 대신 영상 파일 경로로 정의된 상태
    detector = Detector() # 모듈 간 사용될 공통 Detector 정의
    frame_interval = 30 # 기본값은 30이지만 원하는 값으로 변경 가능
    display = True # True: 영상을 함께 시현 / False: 분석만 수행

    run_module(video_path, detector=detector, frame_interval=frame_interval, display=display)

if __name__ == "__main__":
    main()