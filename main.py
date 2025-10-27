import os
import requests
from bs4 import BeautifulSoup


class DownloadNovel:

    cookies = {}

    path = "novels"

    def __init__(self, url: str, path: str = "novels", cookies: dict = {}):
        self.path = path
        self.url = url
        self.cookies = cookies

    def createFolder(self, title: str):
        path = os.path.join(os.path.dirname(__file__), self.path, title)
        # 新建文件夹
        if not os.path.exists(path):
            os.makedirs(path)

        return path

    def getTitle(self, file_name: str):
        with open(
            file_name,
            "r",
            encoding="utf-8",
        ) as f:
            data = f.read().split("\n\n\n\n")

            titles = [sublist.split("\n")[0] for sublist in data]

            return titles

    def download(self):

        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36 Edg/131.0.0.0",
            "Cookie": "; ".join([f"{k}={v}" for k, v in self.cookies.items()]),
        }
        response = requests.get(self.url, headers=headers)
        response.encoding = "utf-8"
        soup = BeautifulSoup(response.content, "lxml")

        # 获取书名
        title = soup.find("h1", class_="story-title")

        if title is None:
            print("获取书名失败")
            exit()

        title = title.get_text()

        path = self.createFolder(title)

        path = os.path.join(path, f"{title}.txt")

        downloadedTitles = self.getTitle(path)
        # 卷数
        volumes = soup.find_all("div", class_="story-catalog")

        with open(path, "a+", encoding="utf-8") as f:

            for volume in volumes:
                # 卷名
                volume_name = volume.find("h3", class_="catalog-title").get_text()
                # 章节数
                chapters = volume.find_all("a")
                for chapter in chapters:
                    chapter_name = chapter.get("title")

                    if chapter_name in downloadedTitles:
                        print(f"{chapter_name} 已下载,跳过")
                        continue

                    chapter_url = chapter.get("href")
                    full_chapter_url = "https://book.sfacg.com" + chapter_url

                    response = requests.get(full_chapter_url, headers=headers)
                    response.encoding = "utf-8"
                    data = BeautifulSoup(response.content, "lxml")

                    print(f"正在下载 {volume_name} {chapter_name}")
                    content = data.find("div", id="ChapterBody")
                    if content is None:
                        print("获取章节内容失败，未知错误")
                        exit()
                    f.write(f"{chapter_name}")
                    content = content.get_text().split("。")
                    content = "\n".join(content)
                    if (
                        len(content) < 800
                        and ("上架" not in content)
                        and ("请假" not in content)
                    ):
                        print(
                            f"获取章节{chapter_name}内容失败，可能为vip章节，请检测是否有vip"
                        )
                        exit()
                    f.write(content)
                    f.write("\n\n\n\n")


if __name__ == "__main__":
    # 修改这里的url和cookies来下载不同的小说
    downloadNovelControl = DownloadNovel(
        url="https://book.sfacg.com/Novel/568750/MainIndex/",
        path="novels",
        cookies={},
    )
    downloadNovelControl.download()
