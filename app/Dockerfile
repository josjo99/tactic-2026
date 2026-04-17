FROM node:24.13-trixie

WORKDIR /app

COPY ./package*.json /app/

COPY ./yarn.lock /app/

COPY . /app/

ENV COREPACK_ENABLE_DOWNLOAD_PROMPT=0

ENV NODE_EXTRA_CA_CERTS="/app/all_ca.crt"

RUN corepack enable && corepack prepare yarn@stable --activate 

EXPOSE 3000

CMD ["sh", "-c", "yarn && yarn run dev --host 0.0.0.0 --port 3000"]