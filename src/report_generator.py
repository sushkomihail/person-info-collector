from datetime import datetime
from typing import List, Dict
import textwrap


def get_sex_text(sex: int) -> str:
    return {0: "не указан", 1: "женский", 2: "мужской"}.get(sex, "неизвестно")


def get_relation_text(relation: int) -> str:
    relations = {
        0: "не указано",
        1: "не женат/не замужем",
        2: "есть друг/есть подруга",
        3: "помолвлен/помолвлена",
        4: "женат/замужем",
        5: "всё сложно",
        6: "в активном поиске",
        7: "влюблён/влюблена",
        8: "в гражданском браке"
    }
    return relations.get(relation, "неизвестно")


def get_political_text(political: int) -> str:
    views = {
        0: "не указаны",
        1: "коммунистические",
        2: "социалистические",
        3: "умеренные",
        4: "либеральные",
        5: "консервативные",
        6: "монархические",
        7: "ультраконсервативные",
        8: "индифферентные",
        9: "либертарианские"
    }
    return views.get(political, "неизвестно")


def format_date(timestamp: int) -> str:
    if not timestamp:
        return "никогда"
    return datetime.fromtimestamp(timestamp).strftime("%d.%m.%Y %H:%M")


def format_count(count: int) -> str:
    if not count:
        return "0"
    return f"{count:,}".replace(",", " ")


class ReportGenerator:
    def __init__(self):
        self.line_width = 100

    def generate_user_info(self, user: Dict) -> str:
        sections = [" " * 35 + "ОСНОВНАЯ ИНФОРМАЦИЯ", "-" * self.line_width]

        name = f"{user.get('first_name', '')} {user.get('last_name', '')}"
        sections.append(f"Имя: {name}")
        sections.append(f"ID: {user.get('id', 'не указан')}")
        sections.append(f"Пол: {get_sex_text(user.get('sex', 0))}")
        sections.append(f"Дата рождения: {user.get('bdate', 'не указана')}")
        sections.append(f"Семейное положение: {get_relation_text(user.get('relation', 0))}")
        sections.append(f"Статус: {user.get('status', 'не указан')}")

        if user.get('city'):
            sections.append(f"Город: {user['city'].get('title', 'не указан')}")
        if user.get('country'):
            sections.append(f"Страна: {user['country'].get('title', 'не указана')}")
        if user.get('home_town'):
            sections.append(f"Родной город: {user['home_town']}")

        sections.append("")

        sections.append(" " * 35 + "КОНТАКТНАЯ ИНФОРМАЦИЯ")
        sections.append("-" * self.line_width)

        contacts_added = False
        if user.get('mobile_phone'):
            sections.append(f"Мобильный телефон:   {user['mobile_phone']}")
            contacts_added = True
        if user.get('home_phone'):
            sections.append(f"Домашний телефон:     {user['home_phone']}")
            contacts_added = True
        if user.get('site'):
            sections.append(f"Сайт:                 {user['site']}")
            contacts_added = True

        if not contacts_added:
            sections.append("Контактная информация не указана")

        sections.append("")
        return "\n".join(sections)


    def generate_personal_info(self, user: Dict) -> str:
        personal = user.get('personal', {})
        if not personal and not user.get('interests') and not user.get('activities'):
            return ""

        sections = [" " * 35 + "ЛИЧНАЯ ИНФОРМАЦИЯ", "-" * self.line_width]

        if personal:
            if personal.get('political'):
                sections.append(f"Политические взгляды:  {get_political_text(personal['political'])}")
            if personal.get('religion'):
                sections.append(f"Религиозные взгляды:   {personal['religion']}")
            if personal.get('inspired_by'):
                sections.append(f"Вдохновляют:           {personal['inspired_by']}")
            if personal.get('people_main'):
                sections.append(f"Главное в людях:       {personal['people_main']}")
            if personal.get('life_main'):
                sections.append(f"Главное в жизни:        {personal['life_main']}")
            if personal.get('smoking'):
                sections.append(f"Отношение к курению:   {personal['smoking']}")
            if personal.get('alcohol'):
                sections.append(f"Отношение к алкоголю:  {personal['alcohol']}")
            if personal.get('langs'):
                sections.append(f"Языки:                  {', '.join(personal['langs'])}")

        sections.append("")
        return "\n".join(sections)

    def generate_interests(self, user: Dict) -> str:
        interests_categories = {
            'interests': 'ИНТЕРЕСЫ',
            'activities': 'АКТИВНОСТИ',
            'music': 'МУЗЫКА',
            'movies': 'ФИЛЬМЫ',
            'tv': 'ТЕЛЕПЕРЕДАЧИ',
            'books': 'КНИГИ',
            'games': 'ИГРЫ',
            'about': 'О СЕБЕ',
            'quotes': 'ЛЮБИМЫЕ ЦИТАТЫ'
        }

        sections = [" " * 35 + "ИНТЕРЕСЫ И УВЛЕЧЕНИЯ", "-" * self.line_width]

        interests_added = False
        for field, title in interests_categories.items():
            value = user.get(field)
            if value:
                sections.append(f"{title}:")
                wrapped = textwrap.fill(value, width=self.line_width-4)
                sections.append(f"    {wrapped}")
                sections.append("")
                interests_added = True

        if not interests_added:
            sections.append("Интересы не указаны\n")

        return "\n".join(sections)

    def generate_education(self, user: Dict) -> str:
        sections = [" " * 35 + "ОБРАЗОВАНИЕ", "-" * self.line_width]

        if user.get('university'):
            sections.append("ВЫСШЕЕ ОБРАЗОВАНИЕ:")
            sections.append(f"  ВУЗ:        {user.get('university_name', 'не указан')}")
            if user.get('faculty_name'):
                sections.append(f"  Факультет:  {user['faculty_name']}")
            if user.get('graduation'):
                sections.append(f"  Год окончания: {user['graduation']}")
            sections.append("")

        schools = user.get('schools', [])
        if schools:
            sections.append("ШКОЛЫ:")
            for school in schools:
                school_info = f"  • {school.get('name', 'не указана')}"
                if school.get('class'):
                    school_info += f" (класс {school['class']})"
                if school.get('year_from') and school.get('year_to'):
                    school_info += f" - {school['year_from']}-{school['year_to']}"
                sections.append(school_info)
            sections.append("")

        if user.get('occupation'):
            occ = user['occupation']
            sections.append("ТЕКУЩАЯ ДЕЯТЕЛЬНОСТЬ:")
            if occ.get('type') == 'work':
                sections.append(f"  Работа:     {occ.get('name', 'не указано')}")
                if occ.get('position'):
                    sections.append(f"  Должность:  {occ['position']}")
            elif occ.get('type') == 'university':
                sections.append(f"  Университет: {occ.get('name', 'не указано')}")
            sections.append("")

        return "\n".join(sections)

    def generate_career(self, user: Dict) -> str:
        career = user.get('career', [])
        military = user.get('military', [])

        if not career and not military:
            return ""

        sections = [" " * 35 + "КАРЬЕРА", "-" * self.line_width]

        if career:
            sections.append("ОПЫТ РАБОТЫ:")
            for job in career:
                sections.append(f"  • {job.get('company', 'не указано')}")
                if job.get('position'):
                    sections.append(f"    Должность: {job['position']}")
                if job.get('from') and job.get('until'):
                    sections.append(f"    Период:    {job['from']} - {job['until']}")
                elif job.get('from'):
                    sections.append(f"    С:         {job['from']}")
                sections.append("")

        if military:
            sections.append("ВОЕННАЯ СЛУЖБА:")
            for service in military:
                if service.get('unit'):
                    sections.append(f"  • Часть: {service['unit']}")
                if service.get('from') and service.get('until'):
                    sections.append(f"    Период: {service['from']} - {service['until']}")
                sections.append("")

        return "\n".join(sections)

    def generate_friends(self, friends: List[Dict]) -> str:
        if not friends:
            return ""

        sections = [" " * 35 + f"ДРУЗЬЯ (всего: {len(friends)})", "-" * self.line_width]
        sorted_friends = sorted(friends, key=lambda x: x.get('first_name', ''))

        sections.append("СПИСОК ДРУЗЕЙ:")
        for friend in sorted_friends:
            name = f"{friend.get('first_name', '')} {friend.get('last_name', '')}"
            sections.append(name)

        sections.append("")
        return "\n".join(sections)

    def generate_groups(self, groups: List[Dict]) -> str:
        if not groups:
            return ""

        sections = [" " * 35 + f"ГРУППЫ (всего: {len(groups)})", "-" * self.line_width]
        sorted_groups = sorted(groups, key=lambda x: x.get('members_count', 0), reverse=True)

        for group in sorted_groups:
            group_type = group.get('type', '')
            type_text = {
                'page': 'публичная страница',
                'group': 'группа',
                'event': 'мероприятие'
            }.get(group_type, group_type)

            sections.append(f"  • {group.get('name', '')}")
            sections.append(f"    ID: {group.get('id', 'не указан')}")
            sections.append(f"    Тип: {type_text}")
            if group.get('members_count'):
                sections.append(f"    Участников: {format_count(group['members_count'])}")
            if group.get('activity'):
                sections.append(f"    Тематика: {group['activity']}")
            sections.append("")

        return "\n".join(sections)

    def generate_wall_posts(self, posts: List[Dict]) -> str:
        if not posts:
            return ""

        sections = [" " * 35 + f"ЗАПИСИ НА СТЕНЕ (последние {len(posts)})", "-" * self.line_width]

        for i, post in enumerate(posts, 1):
            date = format_date(post.get('date', 0))
            text = post.get('text', '')
            if not text:
                text = "[без текста]"

            likes = post.get('likes', {}).get('count', 0)
            comments = post.get('comments', {}).get('count', 0)
            reposts = post.get('reposts', {}).get('count', 0)
            views = post.get('views', {}).get('count', 0)

            sections.append(f"Запись #{i} от {date}:")
            wrapped_text = textwrap.fill(text, width=self.line_width-4)

            for line in wrapped_text.split('\n'):
                sections.append(f"  {line}")

            sections.append(f"  [Лайков: {likes} | Комментов: {comments} | Репостов: {reposts} | Просмотров: {views}]")
            sections.append("")

        return "\n".join(sections)

    def generate(self, dossier: Dict) -> str:
        report_parts = [self.generate_user_info(dossier['profile']), ""]

        personal = self.generate_personal_info(dossier['profile'])
        if personal:
            report_parts.append(personal)
            report_parts.append("")

        interests = self.generate_interests(dossier['profile'])
        if interests:
            report_parts.append(interests)
            report_parts.append("")

        education = self.generate_education(dossier['profile'])
        if education:
            report_parts.append(education)
            report_parts.append("")

        career = self.generate_career(dossier['profile'])
        if career:
            report_parts.append(career)
            report_parts.append("")

        friends_section = self.generate_friends(dossier['friends'])
        if friends_section:
            report_parts.append(friends_section)
            report_parts.append("")

        groups_section = self.generate_groups(dossier['groups'])
        if groups_section:
            report_parts.append(groups_section)
            report_parts.append("")

        posts_section = self.generate_wall_posts(dossier['recent_posts'])
        if posts_section:
            report_parts.append(posts_section)
            report_parts.append("")

        return "\n".join(report_parts)
