FROM nginx:alpine
COPY index.html routes.js /usr/share/nginx/html/
EXPOSE 80
