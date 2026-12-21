FROM nginx:alpine
COPY nginx.conf /etc/nginx/conf.d/default.conf
COPY index.html /usr/share/nginx/html/index.html
COPY login-bg.png logo-claro.png logo-escuro.png icone-t-claro.png icone-t-escuro.png /usr/share/nginx/html/
EXPOSE 3000
