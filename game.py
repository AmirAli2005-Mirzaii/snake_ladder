from dice import Dice
from player import HumanPlayer, ComputerPlayer

class Game:
    """
    کلاس اصلی کنترل‌کننده بازی مار و پله.
    این کلاس مسئول مدیریت کل فرآیند بازی شامل:
    - ایجاد تاس، مارها، نردبان‌ها و بازیکنان
    - مدیریت نوبت‌ها
    - بررسی شرط برد
    - اجرای حلقه اصلی بازی
    """

    def __init__(self):
        """
        سازنده کلاس Game.
        - یک شیء تاس ایجاد می‌کند.
        - لیست مارها و نردبان‌ها را تعریف می‌کند (هر کدام ۷ مورد).
        - دو بازیکن (انسانی و رایانه‌ای) را ایجاد می‌کند.
        - شاخص بازیکن فعلی را روی ۰ (بازیکن اول) قرار می‌دهد.
        - متغیر برنده را خالی می‌گذارد.
        """
        # ایجاد تاس برای بازی
        self._dice = Dice()

        # تعریف مارها به صورت لیستی از تاپل‌ها (سر مار، دم مار)
        self._snakes = [
            (67, 34), (78, 56), (92, 21), (86, 35),
            (44, 5), (59, 25), (73, 41)
        ]

        # تعریف نردبان‌ها به صورت لیستی از تاپل‌ها (ته نردبان، بالای نردبان)
        self._ladders = [
            (12, 27), (45, 67), (23, 56), (78, 95),
            (3, 22), (34, 55), (63, 88)
        ]

        # ایجاد بازیکنان: یکی انسانی و یکی رایانه‌ای
        self._players = [
            HumanPlayer("You"),      # بازیکن اول: انسان
            ComputerPlayer("AI")     # بازیکن دوم: رایانه
        ]

        # شاخص بازیکن فعلی (۰ برای انسان، ۱ برای رایانه)
        self._current_player_index = 0

        # ذخیره برنده (در ابتدا None)
        self._winner = None

    def switch_turn(self):
        """
        تغییر نوبت بین بازیکنان.
        اگر نوبت بازیکن ۰ باشد، به ۱ تغییر می‌کند و بالعکس.
        از فرمول ۱ - شاخص فعلی استفاده می‌کند.
        """
        self._current_player_index = 1 - self._current_player_index

    def check_win(self, player):
        """
        بررسی شرط برنده شدن یک بازیکن.
        اگر موقعیت بازیکن ۱۰۰ یا بیشتر باشد، True برمی‌گرداند.
        پارامتر player: شیء بازیکن مورد بررسی
        """
        return player.get_position() >= 100

    def play_round(self):
        """
        اجرای یک نوبت کامل برای بازیکن فعلی.
        - بازیکن فعلی را دریافت می‌کند.
        - یک جداکننده نمایشی چاپ می‌کند.
        - متد take_turn بازیکن را با تاس، مارها و نردبان‌ها صدا می‌زند.
        - پس از نوبت، شرط برد را بررسی می‌کند.
        - اگر بازیکن برنده شد، برنده را ذخیره کرده و True برمی‌گرداند.
        - در غیر این صورت، نوبت را به بازیکن بعدی می‌دهد و False برمی‌گرداند.
        """
        # دریافت بازیکن فعلی از لیست
        current_player = self._players[self._current_player_index]

        # نمایش جداکننده نوبت
        print("\n" + "=" * 50)
        print(f"{current_player.get_name()}'s turn")
        print("=" * 50)

        # اجرای نوبت بازیکن و دریافت وضعیت ادامه بازی
        game_continues = current_player.take_turn(
            self._dice,
            self._snakes,
            self._ladders
        )

        # بررسی برد بازیکن
        if self.check_win(current_player):
            self._winner = current_player  # ذخیره برنده
            return True                     # بازی تمام شد

        # اگر بازی ادامه دارد و نوبت به پایان رسیده، نوبت را عوض کن
        if game_continues:
            self.switch_turn()

        return False  # بازی ادامه دارد

    def run(self):
        """
        اجرای حلقه اصلی بازی.
        - نمایش پیام خوش‌آمدگویی و قوانین.
        - نمایش لیست مارها و نردبان‌ها.
        - تا زمانی که بازی تمام نشده، نوبت‌ها را اجرا می‌کند.
        - پس از پایان، برنده را اعلام می‌کند.
        """
        # نمایش پیام خوش‌آمدگویی و قوانین
        print("\nWelcome to Snake and Ladder!")
        print("\nSnakes (head -> tail):")
        for head, tail in self._snakes:
            print(f"  {head} -> {tail}")
        print("\nLadders (bottom -> top):")
        for bottom, top in self._ladders:
            print(f"  {bottom} -> {top}")
        print("\n" + "=" * 50)
        print("First to reach 100 wins!")
        print("You need a 6 to start the game.")
        print("Rolling a 6 gives an extra turn.")
        print("You can save a 6 as a shield to halve snake penalties.")
        print("=" * 50)

        # حلقه اصلی بازی
        game_over = False
        while not game_over:
            game_over = self.play_round()  # هر بار یک نوبت اجرا می‌شود

        # نمایش برنده
        if self._winner:
            print("\n" + "=" * 50)
            print(f"{self._winner.get_name()} WINS THE GAME!")
            print("=" * 50)
        else:
            print("\nGame ended unexpectedly.")


if __name__ == "__main__":
    # نقطه شروع برنامه: ایجاد یک شیء Game و اجرای آن
    game = Game()
    game.run()
    