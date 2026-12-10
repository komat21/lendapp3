# 第3回の開始地点（第2回までの完成版）

第2回の備品貸出管理アプリが、そのまま動く状態です。第3回の STEP 0 で、これを使います。
第2回が終わっていない人、環境が壊れた人は、このフォルダから始めてください。

## 使い方

1. このフォルダを OneDrive の外に置き、VS Code で開く（フォルダ名は lendapp など）
2. すでに同じ名前のコンテナがないか.devcontainerの設定ファイルとDocker Desktopのコンテナを確認してある場合は違う名前に変更する。
3. Docker Desktop を起動し、F1 → **Reopen in Container**
4. コンテナ内のターミナル（/app）で実行する

```bash
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver 0.0.0.0:8000
```

4. http://127.0.0.1:8000/ で一覧、/admin/ で管理画面を開く

## 入っているもの

| 場所 | 内容 |
| :--- | :--- |
| compose.yaml / Dockerfile / requirements.txt / .env / .devcontainer/ | 後期第1回と同じ環境（Python 3.14・Django 6.1.3・PostgreSQL 18） |
| config/ | settings.py（env 読み込み・DIRS・日本語・ログイン後の移動先を設定済み）、urls.py |
| templates/ | base.html、registration/login.html |
| equipment/ | models.py（Equipment）、admin.py、forms.py、views.py、urls.py、migrations/0001_initial.py、templates/equipment/ |

## 注意

- `.env` の SECRET_KEY は授業用の仮の値です。公開するアプリでは、必ず自分で作り直してください
- `.env` は Git に上げません（.gitignore に入れてあります）。共有するときは `.env.example` を使います
- 備品の登録は、管理画面か `/new/` から行います。貸出・返却はログインしてから押せます



# システム概要

本システムは、学校や会社などで使用する備品の貸出・返却を管理するWebアプリケーションです。

PythonのDjangoフレームワークを使用して開発しました。

備品の登録・編集・削除、カテゴリ管理、貸出・返却、貸出履歴の確認などができます。

また、ログインしたユーザーは自分の貸出履歴を確認でき、返却予定日を過ぎた備品は赤色・太字で表示されます。

#　成績用課題　追加したもの

難易度１

・カテゴリで絞り込む（/?category=1）

・期限切れを赤・太字で強調する 

難易度２

・「自分の貸出」から返却できるようにする

・備品ごとの貸出履歴ページ（/<pk>/history/）

難易度３

・カテゴリの登録・編集・削除画面

貸出期間を選べる（3日・7日・14日）


