FROM node:24.0.0-alpine

WORKDIR /app

COPY ./package*.json .

RUN npm install --ignore-scripts

COPY . .

RUN npm rebuild

RUN npx quasar build
