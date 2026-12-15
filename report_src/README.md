# Shadowboxing 报告排版源文件

在 Shadowboxing 工作目录下执行。仅用于本机改稿。团队复核不需要重排 PDF，所需文件都在 output/pdf/Shadowboxing-review.zip 内。

排版环境为 macOS、Python 3.12、ReportLab 5.1.3、Pillow 13.0.0、PyMuPDF 2.2 和 Poppler。使用本机 Sarasa SuperTTC、Arial、DIN Alternate 和 Courier New。报告直接读取核验包内的数据。

```bash
python3.12 -B report_src/book.py
python3.12 -B report_src/finalize.py
```

第一条覆盖工作目录 output/pdf/Shadowboxing-review 中的报告。第二条重新导出配图、索引、校验和与 ZIP，然后在临时目录解包检查。需安装 verify/requirements.txt 中的依赖。若修改了脚本，先在核验包内运行 `python3.12 -B verify/run.py --full --log` 更新日志。若改动分页，需同步修改导图页码、正文交叉引用和检查条件。
