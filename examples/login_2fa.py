"""Log in when the account uses SMS two-factor authentication.

Accounts without SMS two-factor authentication log in on the first API call.
Accounts with it raise TwoFactorRequired: Spond has sent an SMS and returned
a challenge instead of an access token. Submit that code with login_2fa().

Do not call login() a second time to obtain a new code — that sends another
SMS. Use resend_2fa() for a new SMS against the same challenge. Too many
password logins raise LoginAttemptsExceeded (errorKey outOfLoginAttempts,
code 1002).

Rename config.py.sample to config.py and set the username and password
before running.
"""

import asyncio

from config import password, username

from spond import TwoFactorRequired, spond


async def main() -> None:
    s = spond.Spond(username=username, password=password)
    try:
        try:
            groups = await s.get_groups()
        except TwoFactorRequired as challenge:
            print(
                f"A code was sent by {challenge.channel} to {challenge.phone_number}."
            )
            # await s.resend_2fa()  # another SMS, same challenge, no new login
            code = input("SMS code: ")
            await s.login_2fa(code)
            groups = await s.get_groups()
        for group in groups or []:
            print(group["name"])
    finally:
        await s.clientsession.close()


asyncio.run(main())
