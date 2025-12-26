install the dependencies here using the following command from the project root directory:

```bash
docker run --rm -v "$PWD/layer:/var/task" --entrypoint /bin/bash public.ecr.aws/lambda/python:3.11   -c "pip install boto3 psycopg2-binary -t python/"
```
