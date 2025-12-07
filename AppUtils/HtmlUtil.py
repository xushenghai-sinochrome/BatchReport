#!D:/IDE/Anaconda3/envs/pytorch python
# -*- coding: UTF-8 -*-
"""
 @Author: Administrator
 @FileName: HtmlUtil.py
 @DateTime: 2025/11/30 19:20
 @SoftWare: PyCharm
 @Author  ：xsh
"""
from PyQt5 import Qt
import os
import sys
class HtmlUtil:

    @staticmethod
    def batch_html_header(batch_date: str, batch_name: str, unit_info1: str, unit_info2: str) -> str:
        """
        生成html页眉
        :return: HTML样式
        """
        left_icon_path: str = "Resource/tables/left_ico.png"
        right_icon_path: str = "Resource/tables/left_ico.png"
        path: str = Qt.QFileInfo(sys.argv[0]).absolutePath()
        left_icon_file = Qt.QFileInfo(f'{path}/{left_icon_path}').absoluteFilePath()
        right_icon_file = Qt.QFileInfo(f'{path}/{right_icon_path}').absoluteFilePath()
        return """
        <!-- 页面内容保持不变 -->
        <div class="report-id">
            <span>{}</span>
            <span>{}</span>
        </div>
        <div class="header">
            <div class="logo-left">
                <img src="file://{}" alt="GenSci Logo">
            </div>
    
            <div class="center-content">
                <h1 class="report-title">Batch Report</h1>
                <div class="unit-info">{}</div>
                <div class="unit-info">{}</div>
            </div>
    
            <div class="logo-right">
                <img src="file://{}" alt="GEA Logo">
            </div>
        </div>
        """.format(batch_date, batch_name, left_icon_file, unit_info1, unit_info2, right_icon_file)

    @staticmethod
    def batch_cover_info(batch_name: str, user_name: str, batch_no: str, batch_id: str, product_code: str,
                         batch_start_time: str, batch_end_time: str, batch_running_time: str) -> str:
        """
        生成HTML封面
        :return: HTML封面
        """
        return """
            <div>
                <table class="name-table">
                    <tr>
                        <th>Batch name:</th>
                        <td>{}</td>
                    </tr>
                    <tr border-bottom: 1px solid red;>
                        <th>User name:</th>
                        <td>{}</td>
                    </tr>
                </table>
                <table class="info-table">
                    <tr>
                        <th>Batch no:</th>
                        <td>{}</td>
                    </tr>
                    <tr>
                        <th>Batch ID:</th>
                        <td>{}</td>
                    </tr>
                    <tr>
                        <th>Product code:</th>
                        <td>{}</td>
                    </tr>
                    <tr>
                        <th>Timezone:</th>
                        <td>China Standard Time</td>
                    </tr>
                    <tr>
                        <th>Batch start time:</th>
                        <td>{}</td>
                    </tr>
                    <tr>
                        <th>Batch end time:</th>
                        <td>{}</td>
                    </tr>
                    <tr>
                        <th>Batch running time:</th>
                        <td>{}</td>
                    </tr>
                </table>
            </div>
            
        """.format(batch_name, user_name, batch_no, batch_id, product_code, batch_start_time, batch_end_time, batch_running_time)

    @staticmethod
    def batch_html_cover_lines() -> str:
        """
        生成HTML表格线
        :return: HTML表格线
        """
        return """
            <div class="remarks-section">
                <div class="remarks-label">Remarks:</div>
                <div class="remarks-lines">
                    <!-- 使用JavaScript动态创建线条 -->
                    <script>
                        const lines = document.querySelector('.remarks-lines');
                        for (let i = 0; i < 20; i++) {
                            const line = document.createElement('div');
                            line.className = 'remarks-line';
                            line.style.top = `${i * 20}px`;
                            lines.appendChild(line);
                        }
                    </script>
                </div>
            </div>

            <div class="checkboxes">
                <div class="checkbox-item">
                    <input type="checkbox" id="batch-passed" name="batch-status">
                    <label for="batch-passed">Batch passed</label>
                </div>
                <div class="checkbox-item">
                    <input type="checkbox" id="batch-failed" name="batch-status">
                    <label for="batch-failed">Batch failed</label>
                </div>
            </div>

            <div class="signature-section">
                <div class="signature-item">
                    <div style="border-bottom: 1px dashed black; width: 150px; height: 40px;margin: 5px 0;"></div>
                    <div style="margin: 5px 0;">Done by</div>
                </div>
                <div class="signature-item">
                    <div style="border-bottom: 1px dashed black; width: 150px; height: 40px;margin: 5px 0;"></div>
                    <div style="margin: 5px 0;">Checked by</div>
                </div>
            </div>
        """


    @staticmethod
    def batch_html_footer(batch_name: str) -> str:
        """
        生成HTML页脚
        :return: HTML页脚
        """
        return """
            <div class="footer">{}</div>
        """.format(batch_name)




    @staticmethod
    def get_batch_report_cover_html(batch_date, batch_name, unit_info1, unit_info2, user_name, batch_no, batch_id, product_code, batch_start_time, batch_end_time, batch_running_time):
        """

        :param batch_date               :
        :param batch_name               :
        :param unit_info1               :
        :param unit_info2               :
        :param user_name                :
        :param batch_no                 :
        :param batch_id                 :
        :param product_code             :
        :param batch_start_time         :
        :param batch_end_time           :
        :param batch_running_time       :
        :return:
        """
        css_style = HtmlUtil.get_batch_report_cover_css()
        batch_header = HtmlUtil.batch_html_header(batch_date, batch_name, unit_info1, unit_info2)
        batch_batch_info = HtmlUtil.batch_cover_info(batch_name, user_name, batch_no, batch_id, product_code, batch_start_time, batch_end_time, batch_running_time)
        batch_cover_lines = HtmlUtil.batch_html_cover_lines()
        batch_footer = HtmlUtil.batch_html_footer(batch_name)
        return """
            <!DOCTYPE html>
            <html lang="zh">
            {}\n
            <body>
            {}\n
            {}\n
            {}\n
            {}\n
            </body>
            </html>
            """.format(css_style, batch_header, batch_batch_info, batch_cover_lines, batch_footer)
    @staticmethod
    def get_batch_report_cover_css() -> str:
        """
        获取批次报告封面样式
        :return: 批次报告封面样式
        """
        filename: str = "Resource/tables/Cover.css"
        path: str = Qt.QFileInfo(sys.argv[0]).absolutePath()
        return open(Qt.QFileInfo(f'{path}/{filename}'), "r", encoding="utf-8").read()

    @staticmethod
    def styled_html_table(data: (list, tuple)) -> str:
        """
        生成HTML表格
        :param data: 数据列表
        :return: HTML表格
        """
        css_style = """
                <style>
                .data-table {
                    border-collapse: collapse;
                    width: 100%;
                    margin: 20px 0;
                }
                .data-table th, .data-table td {
                    border: 1px solid #ddd;
                    padding: 8px;
                    text-align: left;
                }
                .data-table th {
                    background-color: #f2f2f2;
                    font-weight: bold;
                }
                .data-table tr:nth-child(even) {
                    background-color: #f9f9f9;
                }
                </style>
                """
        html = css_style + "<table class='data-table'>\n"

        # 表头
        html += "  <thead>\n    <tr>\n"
        for header in data[0]:
            html += f"      <th>{header}</th>\n"
        html += "    </tr>\n  </thead>\n"

        # 数据行
        html += "  <tbody>\n"
        for row in data[1:]:
            html += "    <tr>\n"
            for cell in row:
                html += f"      <td>{cell}</td>\n"
            html += "    </tr>\n"
        html += "  </tbody>\n"

        html += "</table>"
        return html


