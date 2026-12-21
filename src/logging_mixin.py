class LoggingMixin:
    def __init__(self, *args, **kwargs):
        class_name = self.__class__.__name__
        args_str = ", ".join(repr(a) for a in args)
        kwargs_str = ", ".join(f"{k}={v!r}" for k, v in kwargs.items())
        all_args = ", ".join(filter(None, [args_str, kwargs_str]))

        print(f"{class_name}({all_args})")
        super().__init__(*args, **kwargs)
