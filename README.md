自动从菠萝包下载小说，会自动分卷
需要自行获取登录 cookie

用法

```powershell
pip install -r requirements.txt
```

```python
downloadNovelControl = DownloadNovel(
    url="https://book.sfacg.com/Novel/568750/MainIndex/",
    path="novels",
    cookies={},
)
downloadNovelControl.download()
```
