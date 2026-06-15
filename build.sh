#!/bin/bash
bundle exec jekyll serve
cd _site && grep -rli 'http://localhost:4000' * | xargs -i@ sed -i 's/http:\/\/localhost:4000/https:\/\/www.user.tu-berlin.de\/sleik\//g' @
