###############
#
# Pythonを使った分析環境構築
#
###############

##### Python #####
# Pythonベースイメージのバージョンを3.11に指定
FROM python:3.11-slim


##### セットアップ #####
RUN apt update

# パッケージ管理システム
RUN apt install -y \
    apt-file \
    iproute2 \
    wget

# Python
RUN apt install -y \
    python3-tk \
    python3-dev \
    python3-pip \
    python3-venv 

# 不要になったキャッシュを削除してイメージサイズを減らす
RUN apt clean \
    && rm -rf /var/lib/apt/lists/*


##### Python環境の設定 #####
### 仮想環境設定 ###
ARG virtual_env_name=rdn_generation
ARG virtual_env_path=/venv/${virtual_env_name}
# 仮想環境の構築とパスの設定
RUN python3 -m venv ${virtual_env_path}
ENV PATH="${virtual_env_path}/bin:$PATH"

### ライブラリのインストール ###
COPY requirements.txt /tmp/requirements.txt
RUN pip3 install --upgrade pip \
    && pip3 install -r /tmp/requirements.txt \
    && rm -fr /tmp/requirements.txt


##### コンテナ起動時に実行するコマンド #####
CMD ["/bin/bash"]