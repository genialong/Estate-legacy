FROM nginx:alpine
COPY public/ /usr/share/nginx/html/
RUN printf 'server { listen 8080; root /usr/share/nginx/html; index index.html; absolute_redirect off; }\n' > /etc/nginx/conf.d/default.conf
EXPOSE 8080
