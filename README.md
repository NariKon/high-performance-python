# High Performance Python

## Setup
Update `Dockerfile`'s last line.
```dockerfile
# from
CMD [ "python", "./hello.py" ]

# to
CMD [ "python", "./whateveryouwant.py" ]
```

```sh
$ docker build -t my-python-app .
$ docker run -it --rm --name my-running-app my-python-app
```

More detail: https://hub.docker.com/_/python
