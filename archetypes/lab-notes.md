+++
date = '{{ .Date }}'
draft = true
title = '{{ replace .File.ContentBaseName "-" " " | title }}'
summary = ''
# Keep the ones that fit: experiments, theory, conferences
tags = ['experiments', 'theory', 'conferences']
+++
