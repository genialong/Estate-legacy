FROM nginx:alpine
COPY public/ /usr/share/nginx/html/
RUN printf 'server { listen ${PORT}; root /usr/share/nginx/html; index index.html; }\n' > /etc/nginx/templates/site.conf.template
RUN rm /etc/nginx/conf.d/default.conf
ENV PORT=8080
