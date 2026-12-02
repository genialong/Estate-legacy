FROM nginx:alpine
# CONTACT_EMAIL is a variable set on the Railway service. It replaces the
# __CONTACT_EMAIL__ placeholder in the pages when the site is built.
ARG CONTACT_EMAIL=""
COPY public/ /usr/share/nginx/html/
RUN if [ -n "$CONTACT_EMAIL" ]; then \
      find /usr/share/nginx/html -name '*.html' -exec sed -i "s|__CONTACT_EMAIL__|${CONTACT_EMAIL}|g" {} + ; \
    fi
RUN printf 'server {\n  listen 8080;\n  root /usr/share/nginx/html;\n  index index.html;\n  error_page 404 /404.html;\n  location ~* \\.(css|js|png|jpg|webp|svg)$ { expires 7d; add_header Cache-Control "public"; }\n}\n' > /etc/nginx/conf.d/default.conf
EXPOSE 8080
