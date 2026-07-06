class Player:
    """
    کلاس پایه انتزاعی برای نمایش یک بازیکن در بازی مار و پله.
    این کلاس شامل ویژگی‌های مشترک همه بازیکنان مانند نام، موقعیت، سپرها و
    متدهای پایه برای حرکت، برخورد با مار و نردبان، و ذخیره سپر است.
    """

    def __init__(self, name):
        """
        سازنده کلاس Player.
        پارامتر name: نام بازیکن
        موقعیت اولیه ۰، تعداد سپرها ۰، و وضعیت شروع False تنظیم می‌شود.
        """
        self._name = name          # نام بازیکن
        self._position = 0         # موقعیت فعلی در تخته (۰ تا ۱۰۰)
        self._shields = 0          # تعداد سپرهای ذخیره شده
        self._has_started = False  # آیا بازیکن موفق به ورود به تخته شده است؟

    def move(self, steps):
        """
        حرکت بازیکن به جلو به تعداد steps خانه.
        اگر موقعیت جدید از ۱۰۰ بیشتر شود، بازیکن در همان موقعیت قبلی می‌ماند.
        پارامتر steps: تعداد خانه‌های حرکت
        """
        new_position = self._position + steps
        if new_position <= 100:       # فقط اگر از ۱۰۰ عبور نکرده باشد، حرکت می‌کند
            self._position = new_position

    def apply_snake(self, snake_tail):
        """
        اعمال اثر مار هنگام برخورد با سر مار.
        اگر سپر موجود باشد، افت به نصف کاهش می‌یابد (تقسیم صحیح) و یک سپر مصرف می‌شود.
        در غیر این صورت، بازیکن مستقیماً به دم مار منتقل می‌شود.
        پارامتر snake_tail: خانه مقصد (دم مار)
        """
        if self._shields > 0:        # اگر حداقل یک سپر موجود است
            drop = (self._position - snake_tail) // 2  # نصف مسافت افت
            self._position -= drop                      # حرکت به اندازه نصف افت
            self._shields -= 1                         # مصرف یک سپر
        else:
            self._position = snake_tail                # حرکت مستقیم به دم مار

    def apply_ladder(self, ladder_top):
        """
        اعمال اثر نردبان هنگام برخورد با ته نردبان.
        بازیکن مستقیماً به بالای نردبان منتقل می‌شود.
        پارامتر ladder_top: خانه مقصد (بالای نردبان)
        """
        self._position = ladder_top

    def add_shield(self):
        """
        اضافه کردن یک سپر به تعداد سپرهای بازیکن.
        این متد هنگام ذخیره کردن عدد ۶ به عنوان سپر صدا زده می‌شود.
        """
        self._shields += 1

    def take_turn(self, dice, snakes, ladders):
        """
        متد انتزاعی برای انجام یک نوبت بازی.
        این متد باید توسط زیرکلاس‌ها پیاده‌سازی شود.
        اگر بازیکن برنده شود (موقعیت >= ۱۰۰) False و در غیر این صورت True برمی‌گرداند.
        """
        raise NotImplementedError("زیرکلاس‌ها باید متد take_turn را پیاده‌سازی کنند.")

    # ---------- توابع Getter (دسترسی به ویژگی‌های خصوصی) ----------
    def get_name(self):
        """دریافت نام بازیکن."""
        return self._name

    def get_position(self):
        """دریافت موقعیت فعلی بازیکن."""
        return self._position

    def get_shields(self):
        """دریافت تعداد سپرهای بازیکن."""
        return self._shields


class HumanPlayer(Player):
    """
    کلاس بازیکن انسانی که از Player ارث‌بری می‌کند.
    این کلاس نحوه انجام نوبت توسط کاربر را پیاده‌سازی می‌کند.
    """

    def take_turn(self, dice, snakes, ladders):
        """
        اجرای نوبت بازیکن انسانی.
        - نمایش وضعیت فعلی (نام، موقعیت، سپرها)
        - انتظار برای فشردن Enter توسط کاربر
        - پرتاب تاس و نمایش نتیجه
        - در صورت آمدن ۶: انتخاب بین حرکت یا ذخیره سپر (با دریافت ورودی)
        - در غیر این صورت: حرکت به اندازه عدد تاس
        - بررسی برخورد با مار یا نردبان و اعمال اثر آنها
        - در صورت آمدن ۶، نوبت اضافی داده می‌شود
        - اگر موقعیت به ۱۰۰ یا بیشتر رسید، False برمی‌گرداند (برد)
        """
        while True:     # حلقه برای مدیریت نوبت‌های اضافی در صورت آمدن ۶
            # نمایش وضعیت فعلی
            print(f"\n{self._name} - Position: {self._position}, Shields: {self._shields}")
            input("Press Enter to roll...")

            # پرتاب تاس
            roll = dice.roll()
            print(f"You rolled: {roll}")

            extra_turn = False   # آیا نوبت اضافی داده می‌شود؟
            moved = False        # آیا حرکت انجام شده است؟

            # مدیریت پرتاب ۶
            if roll == 6:
                # اگر قبلاً شروع نکرده، اکنون شروع می‌کند
                if not self._has_started:
                    self._has_started = True

                # دریافت انتخاب کاربر بین حرکت یا ذخیره سپر
                choice = ""
                while choice not in ('m', 's'):
                    choice = input("You rolled 6! Move 6 steps or save as shield? (m/s): ").strip().lower()

                if choice == 'm':
                    self.move(6)       # حرکت ۶ قدم
                    moved = True
                else:                  # ذخیره سپر
                    self.add_shield()
                    print("Shield saved!")
                extra_turn = True      # در هر دو حالت نوبت اضافی می‌گیرد

            else:
                # اگر بازیکن هنوز شروع نکرده باشد، باید ۶ بیاورد
                if not self._has_started:
                    print("You need a 6 to start! Stay at 0.")
                else:
                    self.move(roll)    # حرکت به اندازه عدد تاس
                    moved = True

            # اگر حرکت انجام شده، بررسی مار و نردبان
            if moved:
                # بررسی نردبان‌ها
                for bottom, top in ladders:
                    if self._position == bottom:
                        print(f"Ladder! Climb from {bottom} to {top}")
                        self.apply_ladder(top)
                        break

                # بررسی مارها
                for head, tail in snakes:
                    if self._position == head:
                        print(f"Snake! Slide from {head} to {tail}")
                        self.apply_snake(tail)
                        break

                print(f"New position: {self._position}")

            # بررسی شرط برد
            if self._position >= 100:
                return False       # بازی تمام شد (برنده)

            # اگر نوبت اضافی نباشد، نوبت تمام می‌شود
            if not extra_turn:
                return True        # بازی ادامه دارد


class ComputerPlayer(Player):
    """
    کلاس بازیکن رایانه‌ای که از Player ارث‌بری می‌کند.
    این کلاس نحوه انجام نوبت توسط هوش مصنوعی را پیاده‌سازی می‌کند.
    """

    def take_turn(self, dice, snakes, ladders):
        """
        اجرای نوبت بازیکن رایانه‌ای.
        - نمایش وضعیت فعلی
        - پرتاب تاس به صورت خودکار
        - در صورت آمدن ۶: ذخیره خودکار به عنوان سپر (و نوبت اضافی)
        - در غیر این صورت: حرکت به اندازه عدد تاس
        - بررسی برخورد با مار یا نردبان و اعمال اثر آنها
        - در صورت آمدن ۶، نوبت اضافی داده می‌شود
        - اگر موقعیت به ۱۰۰ یا بیشتر رسید، False برمی‌گرداند (برد)
        """
        while True:     # حلقه برای مدیریت نوبت‌های اضافی در صورت آمدن ۶
            # نمایش وضعیت فعلی
            print(f"\n{self._name} - Position: {self._position}, Shields: {self._shields}")
            print("Computer is rolling...")

            # پرتاب تاس
            roll = dice.roll()
            print(f"Computer rolled: {roll}")

            extra_turn = False   # آیا نوبت اضافی داده می‌شود؟
            moved = False        # آیا حرکت انجام شده است؟

            # مدیریت پرتاب ۶
            if roll == 6:
                # اگر قبلاً شروع نکرده، اکنون شروع می‌کند
                if not self._has_started:
                    self._has_started = True

                # استراتژی رایانه: همیشه ۶ را به عنوان سپر ذخیره می‌کند
                self.add_shield()
                print("Shield saved!")
                extra_turn = True      # نوبت اضافی می‌گیرد

            else:
                # اگر رایانه هنوز شروع نکرده باشد، باید ۶ بیاورد
                if not self._has_started:
                    print("Computer needs a 6 to start! Stay at 0.")
                else:
                    self.move(roll)    # حرکت به اندازه عدد تاس
                    moved = True

            # اگر حرکت انجام شده، بررسی مار و نردبان
            if moved:
                # بررسی نردبان‌ها
                for bottom, top in ladders:
                    if self._position == bottom:
                        print(f"Ladder! Climb from {bottom} to {top}")
                        self.apply_ladder(top)
                        break

                # بررسی مارها
                for head, tail in snakes:
                    if self._position == head:
                        print(f"Snake! Slide from {head} to {tail}")
                        self.apply_snake(tail)
                        break

                print(f"New position: {self._position}")

            # بررسی شرط برد
            if self._position >= 100:
                return False       # بازی تمام شد (برنده)

            # اگر نوبت اضافی نباشد، نوبت تمام می‌شود
            if not extra_turn:
                return True        # بازی ادامه دارد