# Hello Docker 🐳

تطبيق Flask صغير جاهز للتشغيل بـ Docker، ومثال كامل على الرفع لـ GitHub و Docker Hub.

## الملفات

| الملف | الوظيفة |
|---|---|
| `app.py` | التطبيق نفسه (Flask + gunicorn) |
| `requirements.txt` | المكتبات |
| `Dockerfile` | طريقة بناء الصورة |
| `.dockerignore` | ملفات مش هتتبعت للـ build |
| `.gitignore` | ملفات مش هتترفع على GitHub |

## 1) تشغيل Docker

```bash
sudo systemctl start docker      # لو الـ daemon واقف
```

## 2) بناء الصورة وتشغيلها محلياً

```bash
# بناء
docker build -t hello-docker:1.0 .

# تشغيل
docker run -d --name hello -p 8000:8000 hello-docker:1.0

# تجربة
curl http://localhost:8000/healthz
# افتح http://localhost:8000 في المتصفح
```

> **مشكلة DNS وقت الـ build:** لو ظهر `Temporary failure in name resolution` أثناء
> `pip install`، السبب إن الجهاز بيستخدم `systemd-resolved` على `127.0.0.53` والكونتينر
> مش قادر يوصله. الحل السريع:
>
> ```bash
> docker build --network=host -t hello-docker:1.0 .
> ```
>
> والحل الدائم: حط في `/etc/docker/daemon.json` السطر ده وبعدين
> `sudo systemctl restart docker`:
>
> ```json
> { "dns": ["8.8.8.8", "1.1.1.1"] }
> ```

مشاهدة اللوجز / الإيقاف / الحذف:

```bash
docker logs -f hello
docker stop hello && docker rm hello
```

## 3) الرفع على GitHub

```bash
git init
git add .
git commit -m "Add Dockerfile and Flask app"

# اعمل ريبو جديد فاضي على github.com الأول، وبعدين:
git branch -M main
git remote add origin https://github.com/<USERNAME>/<REPO>.git
git push -u origin main
```

## 4) الرفع على Docker Hub

```bash
docker login                                   # اليوزرنيم + الباسورد/التوكن

docker tag hello-docker:1.0 <DOCKERHUB_USER>/hello-docker:1.0
docker tag hello-docker:1.0 <DOCKERHUB_USER>/hello-docker:latest

docker push <DOCKERHUB_USER>/hello-docker:1.0
docker push <DOCKERHUB_USER>/hello-docker:latest
```

أي حد يقدر يشغّلها بعد كده بـ:

```bash
docker run -p 8000:8000 <DOCKERHUB_USER>/hello-docker:latest
```

> **ملاحظة:** Docker Hub بقى محتاج **Personal Access Token** بدل الباسورد العادي
> (Account Settings → Security → New Access Token)، والصلاحية `Read & Write`.
