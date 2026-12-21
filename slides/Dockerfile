FROM node:22-bookworm-slim
WORKDIR /lab/slides
COPY package*.json ./
RUN npm ci --no-audit --no-fund
COPY . .
CMD ["npm", "run", "dev"]
