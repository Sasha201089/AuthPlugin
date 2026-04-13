from endstone.plugin import Plugin
from endstone.command import Command, CommandSender
from endstone.form import ActionForm, ModalForm, TextInput
from endstone.event import event_handler, PlayerJoinEvent, PlayerDeathEvent, ActorDamageEvent
from .db import *
from pathlib import Path
import os

class AuthPlugin(Plugin):
    api_version = "0.11"

    def on_enable(self) -> None:
        self.logger.info("ПЛАГИН AUTH УСПЕШНО ПОДГОТОВЛЕН")
        self.path = "db.json"
        create_json(Path(self.path))
        self.register_events(self)

    def on_load(self):
        self.logger.info("ПЛАГИН AUTH ЗАГРУЖЕН")

    def on_registration(self, player, response):
        import json
        data = json.loads(response)

        password = data[0]
        base_data = {"password" : password, "inventory" : {"glock18" : "active"}, "money" : 0}
        write_and_register_player_data(player.name, self.path, base_data)
        player.send_message("§aВы успешно зарегестрировались!")

    def on_login(self, player, response):
        import json
        data = json.loads(response)

        password = data[0]
        player_data = get_player_data(player.name, self.path)
        if player_data["password"] == password:
            player.send_message("§aВы успешно вошли!")
        else:
            form = ActionForm("§4Ошибка!")
            form.content = "§cНеверный пароль!"
            form.add_button(
                text="ОК",
                on_click=lambda player: self.login_with(player)
            )
            player.send_form(form)

    @event_handler
    def on_player_join(self, event: PlayerJoinEvent):
        player = event.player
        if player_in_db(player.name, self.path) == False:
            player.send_message("§aДобро пожаловать! Пожалуйста, пройдите регистрацию.")

            form = ModalForm(submit_button="Зарегистрироваться")
            form.title = "Регистрация"

            form.add_control(TextInput(label="Пароль:", placeholder="******"))

            form.on_submit = lambda p, response: self.on_registration(p, response)
            form.on_close = lambda p: self.reg_with(p)
            player.send_form(form)
        else:
            player.send_message("§aДобро пожаловать! Пожалуйста, войдите.")

            form = ModalForm(submit_button="Войти")
            form.title = "Вход"

            form.add_control(TextInput(label="Пароль:", placeholder="******"))

            form.on_submit = lambda p, response: self.on_login(p, response)
            form.on_close = lambda p: self.login_with(p)
            player.send_form(form)

    def reg_with(self, player):
        form = ModalForm(submit_button="Зарегистрироваться")
        form.title = "Регистрация"
        form.add_control(TextInput(label="Пароль:", placeholder="******"))

        form.on_submit = lambda p, response: self.on_registration(p, response)
        form.on_close = lambda p: self.reg_with(p)

        player.send_form(form)

    def login_with(self, player):
        form = ModalForm(submit_button="Войти")
        form.title = "Вход"

        form.add_control(TextInput(label="Пароль:", placeholder="******"))

        form.on_submit = lambda p, response: self.on_login(p, response)
        form.on_close = lambda p: self.login_with(p)
        player.send_form(form)

