# 自托管 StreamTV 订阅源与在线门户。请在仓库根目录构建。
FROM nginx:1.27-alpine

COPY docker/nginx.conf /etc/nginx/conf.d/default.conf

COPY docs/index.html /usr/share/nginx/html/index.html
COPY status.json live.m3u live.txt epg.xml.gz /usr/share/nginx/html/
COPY playlists /usr/share/nginx/html/playlists
COPY adult.m3u adult.txt epg_upstream.txt /usr/share/nginx/html/

EXPOSE 80
