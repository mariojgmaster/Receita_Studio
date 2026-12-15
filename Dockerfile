FROM node:22-bookworm-slim AS build
WORKDIR /app
COPY package.json ./
RUN npm install
COPY . .
RUN npm run build
FROM node:22-bookworm-slim
WORKDIR /app
RUN apt-get update && apt-get install -y --no-install-recommends chromium ghostscript fonts-liberation ca-certificates && rm -rf /var/lib/apt/lists/*
COPY --from=build /app /app
ENV HOST=0.0.0.0 PORT=3000 STUDIO_DATA=/data CHROME_PATH=/usr/bin/chromium
RUN mkdir -p /data && chown -R node:node /app /data
USER node
VOLUME ["/data"]
EXPOSE 3000
CMD ["npm","start"]
