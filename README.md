# かんたん電卓

Flaskを使ったサーバーサイドの電卓Webアプリです。

## 機能
- 足し算・引き算・掛け算・割り算
- 小数点、符号変更、パーセント
- 計算処理はFlaskの `/calculate` に送信してサーバー側で実行

## 起動方法
```bash
pip install -r requirements.txt
python app.py
```

ブラウザで http://127.0.0.1:5000 を開きます。
