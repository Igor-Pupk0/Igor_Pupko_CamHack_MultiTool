FROM alpine

RUN apk add python3
RUN python3 -m venv /root/.venv
COPY . /root/Igor_Pupko_CamHack_MultiTool
WORKDIR /root/Igor_Pupko_CamHack_MultiTool/
RUN /root/.venv/bin/pip install -r requirements.txt
CMD /root/.venv/bin/python3 main.py
