FROM nginx:alpine
WORKDIR /usr/share/nginx/html
COPY index.html sunset.jpg ./
EXPOSE 80
CMD ["nginx", "-g", "daemon off;"]
