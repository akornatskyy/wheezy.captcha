from wheezy.core.descriptors import attribute


class CaptchaMixin:
    @attribute
    def challenge_code(self):
        return self.captcha_context.get_challenge_code(self.request)

    def validate_captcha(self):
        return self.captcha_context.validate(self.request, self.errors, self._)

    def captcha_widget(self, path):
        ctx = self.captcha_context
        return (
            f'<img id="captcha" src="{path}?{ctx.challenge_key}='
            f'{self.challenge_code}" title="'
            f'{self._("If you cannot read, click to generate a new one.")}" />'
            f'<input type="hidden" name="{ctx.challenge_key}" '
            f'value="{self.challenge_code}" />'
        )
