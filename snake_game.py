import pygame
import random
import sys
import os
import time
import json
from enum import Enum

os.environ['SDL_VIDEODRIVER'] = 'cocoa'

print("Starting Snake Game...")
print("Initializing Pygame...")

pygame.init()

if not pygame.get_init():
    print("Error: Pygame failed to initialize!")
    sys.exit(1)
    
print("Pygame successfully initialized!")

# Language system
class Localization:
    def __init__(self):
        self.current_language = 'en'
        self.translations = {
            'en': {
                # Main menu
                'title': 'SNAKE',
                'select_mode': 'Select Game Mode',
                'classic_mode': 'CLASSIC GAME',
                'time_attack': 'TIME ATTACK',
                'challenge_mode': 'CHALLENGE MODE',
                'speedrun': 'SPEEDRUN',
                'maze': 'MAZE',
                'settings': 'SETTINGS',
                'records': 'RECORDS',
                
                # Game UI
                'score': 'Score',
                'super_food': 'Super Food',
                'time': 'Time',
                'target': 'Target',
                'speed_boost': 'Speed Boost',
                'shield': 'Shield',
                'ghost_mode': 'Ghost Mode',
                'uses': 'uses',
                'seconds': 's',
                
                # Game over
                'game_over': 'GAME OVER',
                'base_score': 'Base Score',
                'total': 'TOTAL',
                'points': 'points',
                'restart_hint': 'Press SPACE to restart or ESC for menu',
                
                # Settings
                'language': 'Language',
                'field_size': 'Field Size',
                'game_speed': 'Game Speed',
                'small': 'Small',
                'medium': 'Medium',
                'large': 'Large',
                'slow': 'Slow',
                'normal': 'Normal',
                'fast': 'Fast',
                'very_fast': 'Very Fast',
                'apply': 'Apply',
                'back': 'Back',
                'english': 'English',
                'russian': 'Русский',
                'latvian': 'Latviešu',
                'exit': 'Exit',
                
                # Records system
                'no_records': 'No records yet',
                'date': 'Date',
                'score': 'Score',
                'time': 'Time',
                'new_record': 'NEW RECORD!',
                'personal_best': 'Personal Best!',
                
                # Achievements system
                'achievements': 'Achievements',
                'achievement_unlocked': 'ACHIEVEMENT UNLOCKED!',
                'progress': 'Progress',
                'unlocked': 'Unlocked',
                'locked': 'Locked',
                
                # Achievement names and descriptions
                'first_blood': 'First Blood',
                'first_blood_desc': 'Eat your first food',
                'sniper': 'Sniper',
                'sniper_desc': 'Eat 10 food without hitting obstacles',
                'wall_breaker': 'Wall Breaker', 
                'wall_breaker_desc': 'Pass through 50 obstacles using teleportation',
                'speed_demon': 'Speed Demon',
                'speed_demon_desc': 'Score 100 points in 3 minutes',
                'survivor': 'Survivor',
                'survivor_desc': 'Survive for 5 minutes in classic mode',
                'glutton': 'Glutton',
                'glutton_desc': 'Eat 100 food in one game',
                'power_user': 'Power User',
                'power_user_desc': 'Use 20 power-ups in one game',
                'super_eater': 'Super Eater',
                'super_eater_desc': 'Eat 10 super food',
                'ghost_master': 'Ghost Master',
                'ghost_master_desc': 'Use ghost mode for 60 seconds total',
                'shield_expert': 'Shield Expert',
                'shield_expert_desc': 'Block 25 collisions with shield',
                'speedster': 'Speedster',
                'speedster_desc': 'Use speed boost for 30 seconds total',
                'maze_runner': 'Maze Runner',
                'maze_runner_desc': 'Complete maze mode 5 times',
                'challenger': 'Challenger',
                'challenger_desc': 'Complete 10 challenge tasks',
                'time_master': 'Time Master',
                'time_master_desc': 'Score 150+ points in time attack',
                'perfectionist': 'Perfectionist',
                'perfectionist_desc': 'Complete speedrun in under 60 seconds',
                
                # Development placeholders
                'in_development': '(In Development)',
                'coming_soon': 'Coming Soon',
                'press_esc_return': 'Press ESC to return'
            },
            'ru': {
                # Main menu
                'title': 'ЗМЕЙКА',
                'select_mode': 'Выберите режим игры',
                'classic_mode': 'КЛАССИЧЕСКАЯ ИГРА',
                'time_attack': 'РЕЖИМ НА ВРЕМЯ',
                'challenge_mode': 'ЧЕЛЛЕНДЖ-РЕЖИМ',
                'speedrun': 'СПИДРАН',
                'maze': 'ЛАБИРИНТ',
                'settings': 'НАСТРОЙКИ',
                'records': 'РЕКОРДЫ',
                
                # Game UI
                'score': 'Счет',
                'super_food': 'Супереда',
                'time': 'Время',
                'target': 'Цель',
                'speed_boost': 'Ускорение',
                'shield': 'Щит',
                'ghost_mode': 'Призрак',
                'uses': 'исп.',
                'seconds': 'с',
                
                # Game over
                'game_over': 'ИГРА ОКОНЧЕНА',
                'base_score': 'Базовый счет',
                'total': 'ИТОГО',
                'points': 'очков',
                'restart_hint': 'Нажмите ПРОБЕЛ для перезапуска или ESC для меню',
                
                # Settings
                'language': 'Язык',
                'field_size': 'Размер поля',
                'game_speed': 'Скорость игры',
                'small': 'Маленькое',
                'medium': 'Среднее',
                'large': 'Большое',
                'slow': 'Медленно',
                'normal': 'Нормально',
                'fast': 'Быстро',
                'very_fast': 'Очень быстро',
                'apply': 'Применить',
                'back': 'Назад',
                'english': 'English',
                'russian': 'Русский',
                'latvian': 'Latviešu',
                'exit': 'Выход',
                
                # Records system
                'no_records': 'Пока нет рекордов',
                'date': 'Дата',
                'score': 'Счет',
                'time': 'Время',
                'new_record': 'НОВЫЙ РЕКОРД!',
                'personal_best': 'Личный рекорд!',
                
                # Achievements system
                'achievements': 'Достижения',
                'achievement_unlocked': 'ДОСТИЖЕНИЕ ПОЛУЧЕНО!',
                'progress': 'Прогресс',
                'unlocked': 'Открыто',
                'locked': 'Заблокировано',
                
                # Achievement names and descriptions
                'first_blood': 'Первая кровь',
                'first_blood_desc': 'Съешьте первую еду',
                'sniper': 'Снайпер',
                'sniper_desc': 'Съешьте 10 еды подряд без столкновений',
                'wall_breaker': 'Разрушитель стен', 
                'wall_breaker_desc': 'Пройдите сквозь 50 препятствий телепортацией',
                'speed_demon': 'Демон скорости',
                'speed_demon_desc': 'Наберите 100 очков за 3 минуты',
                'survivor': 'Выживший',
                'survivor_desc': 'Выживите 5 минут в классическом режиме',
                'glutton': 'Обжора',
                'glutton_desc': 'Съешьте 100 еды за одну игру',
                'power_user': 'Мастер усилений',
                'power_user_desc': 'Используйте 20 усилений за одну игру',
                'super_eater': 'Супер едок',
                'super_eater_desc': 'Съешьте 10 супер еды',
                'ghost_master': 'Мастер призрак',
                'ghost_master_desc': 'Используйте режим призрака 60 секунд всего',
                'shield_expert': 'Эксперт щита',
                'shield_expert_desc': 'Заблокируйте 25 столкновений щитом',
                'speedster': 'Скоростник',
                'speedster_desc': 'Используйте ускорение 30 секунд всего',
                'maze_runner': 'Бегун лабиринта',
                'maze_runner_desc': 'Завершите режим лабиринт 5 раз',
                'challenger': 'Испытатель',
                'challenger_desc': 'Выполните 10 заданий испытаний',
                'time_master': 'Мастер времени',
                'time_master_desc': 'Наберите 150+ очков в режиме на время',
                'perfectionist': 'Перфекционист',
                'perfectionist_desc': 'Завершите спидран менее чем за 60 секунд',
                
                # Development placeholders
                'in_development': '(В разработке)',
                'coming_soon': 'Скоро',
                'press_esc_return': 'Нажмите ESC для возврата'
            },
            'lv': {
                # Main menu
                'title': 'ČŪSKA',
                'select_mode': 'Izvēlieties spēles režīmu',
                'classic_mode': 'KLASISKĀ SPĒLE',
                'time_attack': 'LAIKA UZBRUKUMS',
                'challenge_mode': 'IZAICINĀJUMA REŽĪMS',
                'speedrun': 'ĀTRUMS',
                'maze': 'LABIRINTS',
                'settings': 'IESTATĪJUMI',
                'records': 'REKORDI',
                
                # Game UI
                'score': 'Rezultāts',
                'super_food': 'Super Ēdiens',
                'time': 'Laiks',
                'target': 'Mērķis',
                'speed_boost': 'Ātruma Palielinājums',
                'shield': 'Aizsargs',
                'ghost_mode': 'Spoku Režīms',
                'uses': 'izmanto',
                'seconds': 's',
                
                # Game over
                'game_over': 'SPĒLE BEIGUSIES',
                'base_score': 'Pamata Rezultāts',
                'total': 'KOPĀ',
                'points': 'punkti',
                'restart_hint': 'Nospiediet SPACE, lai restartētu vai ESC izvēlnei',
                
                # Settings
                'language': 'Valoda',
                'field_size': 'Lauka Izmērs',
                'game_speed': 'Spēles Ātrums',
                'small': 'Mazs',
                'medium': 'Vidējs',
                'large': 'Liels',
                'slow': 'Lēni',
                'normal': 'Normāli',
                'fast': 'Ātri',
                'very_fast': 'Ļoti Ātri',
                'apply': 'Piemērot',
                'back': 'Atpakaļ',
                'english': 'English',
                'russian': 'Русский',
                'latvian': 'Latviešu',
                'exit': 'Iziet',
                
                # Records system
                'no_records': 'Vēl nav rekordu',
                'date': 'Datums',
                'score': 'Rezultāts',
                'time': 'Laiks',
                'new_record': 'JAUNS REKORDS!',
                'personal_best': 'Personīgais rekords!',
                
                # Achievements system
                'achievements': 'Sasniegumi',
                'achievement_unlocked': 'SASNIEGUMS ATBLOĶĒTS!',
                'progress': 'Progress',
                'unlocked': 'Atbloķēts',
                'locked': 'Bloķēts',
                
                # Achievement names and descriptions
                'first_blood': 'Pirmā asins',
                'first_blood_desc': 'Apēdiet savu pirmo ēdienu',
                'sniper': 'Snaiperis',
                'sniper_desc': 'Apēdiet 10 ēdienus bez sadursmēm',
                'wall_breaker': 'Sienu lauzējs', 
                'wall_breaker_desc': 'Izejiet cauri 50 šķēršļiem ar teleportāciju',
                'speed_demon': 'Ātruma dēmons',
                'speed_demon_desc': 'Iegūstiet 100 punktus 3 minūtēs',
                'survivor': 'Izdzīvotājs',
                'survivor_desc': 'Izdzīvojiet 5 minūtes klasiskajā režīmā',
                'glutton': 'Rijējs',
                'glutton_desc': 'Apēdiet 100 ēdienus vienā spēlē',
                'power_user': 'Spēku meistars',
                'power_user_desc': 'Izmantojiet 20 pastiprinājumus vienā spēlē',
                'super_eater': 'Super ēdājs',
                'super_eater_desc': 'Apēdiet 10 super ēdienus',
                'ghost_master': 'Spoku meistars',
                'ghost_master_desc': 'Izmantojiet spoku režīmu 60 sekundes kopā',
                'shield_expert': 'Vairogu eksperts',
                'shield_expert_desc': 'Bloķējiet 25 sadursmes ar vairogs',
                'speedster': 'Ātrumnieks',
                'speedster_desc': 'Izmantojiet ātruma pastiprinājumu 30 sekundes kopā',
                'maze_runner': 'Labirinta skrējējs',
                'maze_runner_desc': 'Pabeidziet labirinta režīmu 5 reizes',
                'challenger': 'Izaicinātājs',
                'challenger_desc': 'Pabeidziet 10 izaicinājumu uzdevumus',
                'time_master': 'Laika meistars',
                'time_master_desc': 'Iegūstiet 150+ punktus laika uzbrukumā',
                'perfectionist': 'Perfekcionists',
                'perfectionist_desc': 'Pabeidziet ātrumskrējienu mazāk nekā 60 sekundēs',
                
                # Development placeholders
                'in_development': '(Izstrādē)',
                'coming_soon': 'Drīzumā',
                'press_esc_return': 'Nospiediet ESC, lai atgrieztos'
            }
        }
    
    def get_text(self, key):
        return self.translations.get(self.current_language, {}).get(key, key)
    
    def set_language(self, language):
        if language in self.translations:
            self.current_language = language

# Settings system
class Settings:
    def __init__(self):
        self.settings_file = 'game_settings.json'
        self.default_settings = {
            'language': 'en',
            'field_size': 'medium',  # small, medium, large
            'game_speed': 'normal'   # slow, normal, fast, very_fast
        }
        self.settings = self.load_settings()
        
    def load_settings(self):
        try:
            if os.path.exists(self.settings_file):
                with open(self.settings_file, 'r') as f:
                    loaded_settings = json.load(f)
                # Merge with defaults to ensure all keys exist
                settings = self.default_settings.copy()
                settings.update(loaded_settings)
                return settings
        except Exception as e:
            print(f"Error loading settings: {e}")
        return self.default_settings.copy()
    
    def save_settings(self):
        try:
            with open(self.settings_file, 'w') as f:
                json.dump(self.settings, f, indent=2)
        except Exception as e:
            print(f"Error saving settings: {e}")
    
    def get(self, key):
        return self.settings.get(key, self.default_settings.get(key))
    
    def set(self, key, value):
        self.settings[key] = value
        self.save_settings()
    
    def get_field_dimensions(self):
        size = self.get('field_size')
        if size == 'small':
            return 800, 600, 20  # width, height, cell_size
        elif size == 'large':
            return 1200, 800, 20
        else:  # medium
            return 1000, 700, 20
    
    def get_game_speed(self):
        speed = self.get('game_speed')
        speed_map = {
            'slow': 200,
            'normal': 150,
            'fast': 100,
            'very_fast': 75
        }
        return speed_map.get(speed, 150)

# Records system
class RecordsManager:
    def __init__(self):
        self.records_file = 'game_records.json'
        self.records = self.load_records()
        
    def load_records(self):
        try:
            if os.path.exists(self.records_file):
                with open(self.records_file, 'r') as f:
                    return json.load(f)
        except Exception as e:
            print(f"Error loading records: {e}")
        
        # Default empty records structure
        return {
            'classic': [],
            'time_attack': [],
            'speedrun': [],
            'maze': [],
            'challenge': []
        }
    
    def save_records(self):
        try:
            with open(self.records_file, 'w') as f:
                json.dump(self.records, f, indent=2)
        except Exception as e:
            print(f"Error saving records: {e}")
    
    def add_record(self, mode, score, game_time=None):
        """Add a new record and return if it's a new best"""
        import datetime
        
        record = {
            'score': score,
            'date': datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'time': game_time
        }
        
        if mode not in self.records:
            self.records[mode] = []
        
        # Add new record
        self.records[mode].append(record)
        
        # Sort by score (descending) for most modes, by time (ascending) for speedrun
        if mode == 'speedrun':
            # For speedrun, lower time is better (but only if score reached target)
            self.records[mode].sort(key=lambda x: (x['score'], -x.get('time', float('inf'))))
        else:
            # For other modes, higher score is better
            self.records[mode].sort(key=lambda x: x['score'], reverse=True)
        
        # Keep only top 3
        self.records[mode] = self.records[mode][:3]
        
        self.save_records()
        
        # Check if it's a new best (first in list)
        return self.records[mode][0] == record
    
    def get_records(self, mode):
        """Get top 3 records for a mode"""
        return self.records.get(mode, [])
    
    def is_new_record(self, mode, score):
        """Check if score would be a new record"""
        mode_records = self.get_records(mode)
        if len(mode_records) < 3:
            return True
        
        if mode == 'speedrun':
            # For speedrun, check if score is better or equal with better time
            return score >= mode_records[-1]['score']
        else:
            # For other modes, check if score is higher
            return score > mode_records[-1]['score']

# Achievements system
class AchievementsManager:
    def __init__(self):
        self.achievements_file = 'game_achievements.json'
        self.achievements_data = self._define_achievements()
        self.user_achievements = self.load_achievements()
        self.session_stats = self._reset_session_stats()
        self.notifications = []  # Active achievement notifications
        
    def _define_achievements(self):
        """Define all available achievements with their criteria"""
        return {
            'first_blood': {
                'icon': '1ST',
                'criteria': {'type': 'food_eaten', 'target': 1}
            },
            'sniper': {
                'icon': 'SNP', 
                'criteria': {'type': 'food_streak', 'target': 10}
            },
            'wall_breaker': {
                'icon': 'WAL',
                'criteria': {'type': 'obstacles_passed', 'target': 50}
            },
            'speed_demon': {
                'icon': 'SPD',
                'criteria': {'type': 'score_in_time', 'target': 100, 'time_limit': 180}
            },
            'survivor': {
                'icon': 'SUR',
                'criteria': {'type': 'survive_time', 'target': 300, 'mode': 'classic'}
            },
            'glutton': {
                'icon': 'GLT',
                'criteria': {'type': 'food_in_game', 'target': 100}
            },
            'power_user': {
                'icon': 'PWR',
                'criteria': {'type': 'powerups_in_game', 'target': 20}
            },
            'super_eater': {
                'icon': 'SUP',
                'criteria': {'type': 'super_food_eaten', 'target': 10}
            },
            'ghost_master': {
                'icon': 'GHO',
                'criteria': {'type': 'ghost_time_total', 'target': 60}
            },
            'shield_expert': {
                'icon': 'SHD',
                'criteria': {'type': 'shield_blocks', 'target': 25}
            },
            'speedster': {
                'icon': 'RUN',
                'criteria': {'type': 'speed_time_total', 'target': 30}
            },
            'maze_runner': {
                'icon': 'MAZ',
                'criteria': {'type': 'mode_completions', 'target': 5, 'mode': 'maze'}
            },
            'challenger': {
                'icon': 'CHL',
                'criteria': {'type': 'challenge_tasks', 'target': 10}
            },
            'time_master': {
                'icon': 'TIM',
                'criteria': {'type': 'mode_high_score', 'target': 150, 'mode': 'time_attack'}
            },
            'perfectionist': {
                'icon': 'PER',
                'criteria': {'type': 'speedrun_time', 'target': 60}
            }
        }
    
    def _reset_session_stats(self):
        """Reset statistics for current game session"""
        return {
            'food_eaten': 0,
            'food_streak': 0,
            'obstacles_passed': 0,
            'powerups_used': 0,
            'super_food_eaten': 0,
            'ghost_time': 0,
            'shield_blocks': 0,
            'speed_time': 0,
            'challenge_tasks_completed': 0,
            'game_start_time': time.time(),
            'mode_completions': {}
        }
    
    def load_achievements(self):
        """Load user's achievement progress"""
        try:
            if os.path.exists(self.achievements_file):
                with open(self.achievements_file, 'r') as f:
                    data = json.load(f)
                    return data
        except Exception as e:
            print(f"Error loading achievements: {e}")
        
        # Default achievement progress
        return {
            'unlocked': [],
            'progress': {},
            'total_stats': {
                'food_eaten': 0,
                'obstacles_passed': 0,
                'super_food_eaten': 0,
                'ghost_time_total': 0,
                'shield_blocks': 0,
                'speed_time_total': 0,
                'challenge_tasks': 0,
                'mode_completions': {}
            }
        }
    
    def save_achievements(self):
        """Save achievement progress to file"""
        try:
            with open(self.achievements_file, 'w') as f:
                json.dump(self.user_achievements, f, indent=2)
        except Exception as e:
            print(f"Error saving achievements: {e}")
    
    def start_game_session(self, mode):
        """Initialize stats for new game session"""
        self.session_stats = self._reset_session_stats()
        self.session_stats['mode'] = mode
    
    def update_stat(self, stat_name, value=1):
        """Update a statistic and check for achievements"""
        if stat_name in self.session_stats:
            self.session_stats[stat_name] += value
            
            # Also update total stats
            if stat_name in self.user_achievements['total_stats']:
                self.user_achievements['total_stats'][stat_name] += value
        
        # Check for newly unlocked achievements
        self._check_achievements()
    
    def _check_achievements(self):
        """Check if any achievements should be unlocked"""
        for achievement_id, achievement in self.achievements_data.items():
            if achievement_id in self.user_achievements['unlocked']:
                continue  # Already unlocked
                
            criteria = achievement['criteria']
            unlocked = False
            
            # Check different types of criteria
            if criteria['type'] == 'food_eaten':
                unlocked = self.session_stats['food_eaten'] >= criteria['target']
            elif criteria['type'] == 'food_streak':
                unlocked = self.session_stats['food_streak'] >= criteria['target']
            elif criteria['type'] == 'obstacles_passed':
                unlocked = self.user_achievements['total_stats']['obstacles_passed'] >= criteria['target']
            elif criteria['type'] == 'score_in_time':
                elapsed = time.time() - self.session_stats['game_start_time']
                # This will be checked externally when score updates
                pass
            elif criteria['type'] == 'survive_time':
                elapsed = time.time() - self.session_stats['game_start_time']
                if 'mode' in criteria:
                    unlocked = (elapsed >= criteria['target'] and 
                              self.session_stats.get('mode') == criteria['mode'])
                else:
                    unlocked = elapsed >= criteria['target']
            elif criteria['type'] == 'food_in_game':
                unlocked = self.session_stats['food_eaten'] >= criteria['target']
            elif criteria['type'] == 'powerups_in_game':
                unlocked = self.session_stats['powerups_used'] >= criteria['target']
            elif criteria['type'] == 'super_food_eaten':
                unlocked = self.user_achievements['total_stats']['super_food_eaten'] >= criteria['target']
            elif criteria['type'] == 'ghost_time_total':
                unlocked = self.user_achievements['total_stats']['ghost_time_total'] >= criteria['target']
            elif criteria['type'] == 'shield_blocks':
                unlocked = self.user_achievements['total_stats']['shield_blocks'] >= criteria['target']
            elif criteria['type'] == 'speed_time_total':
                unlocked = self.user_achievements['total_stats']['speed_time_total'] >= criteria['target']
            elif criteria['type'] == 'challenge_tasks':
                unlocked = self.user_achievements['total_stats']['challenge_tasks'] >= criteria['target']
            
            if unlocked:
                self._unlock_achievement(achievement_id)
    
    def check_score_achievements(self, score, mode):
        """Check score-based achievements"""
        for achievement_id, achievement in self.achievements_data.items():
            if achievement_id in self.user_achievements['unlocked']:
                continue
                
            criteria = achievement['criteria']
            
            if criteria['type'] == 'score_in_time':
                elapsed = time.time() - self.session_stats['game_start_time']
                if score >= criteria['target'] and elapsed <= criteria['time_limit']:
                    self._unlock_achievement(achievement_id)
            elif criteria['type'] == 'mode_high_score':
                if mode == criteria['mode'] and score >= criteria['target']:
                    self._unlock_achievement(achievement_id)
    
    def check_time_achievements(self, completion_time, mode):
        """Check time-based achievements for game completion"""
        for achievement_id, achievement in self.achievements_data.items():
            if achievement_id in self.user_achievements['unlocked']:
                continue
                
            criteria = achievement['criteria']
            
            if criteria['type'] == 'speedrun_time':
                if mode == 'speedrun' and completion_time <= criteria['target']:
                    self._unlock_achievement(achievement_id)
            elif criteria['type'] == 'mode_completions':
                if mode == criteria['mode']:
                    mode_count = self.user_achievements['total_stats']['mode_completions'].get(mode, 0) + 1
                    self.user_achievements['total_stats']['mode_completions'][mode] = mode_count
                    if mode_count >= criteria['target']:
                        self._unlock_achievement(achievement_id)
    
    def _unlock_achievement(self, achievement_id):
        """Unlock an achievement and create notification"""
        if achievement_id not in self.user_achievements['unlocked']:
            self.user_achievements['unlocked'].append(achievement_id)
            
            # Create notification
            notification = {
                'id': achievement_id,
                'icon': self.achievements_data[achievement_id]['icon'],
                'title': localization.get_text(achievement_id),
                'description': localization.get_text(f"{achievement_id}_desc"),
                'show_time': time.time(),
                'duration': 4.0,  # Show for 4 seconds
                'alpha': 0,
                'state': 'appearing'  # appearing, showing, disappearing
            }
            self.notifications.append(notification)
            
            self.save_achievements()
            print(f"Achievement unlocked: {achievement_id}")
    
    def update_notifications(self):
        """Update achievement notification animations"""
        current_time = time.time()
        
        for notification in self.notifications[:]:  # Copy list to modify during iteration
            elapsed = current_time - notification['show_time']
            
            if notification['state'] == 'appearing':
                # Fade in over 0.5 seconds
                if elapsed < 0.5:
                    notification['alpha'] = int(255 * (elapsed / 0.5))
                else:
                    notification['alpha'] = 255
                    notification['state'] = 'showing'
            
            elif notification['state'] == 'showing':
                # Show fully for middle duration
                if elapsed > notification['duration'] - 0.5:
                    notification['state'] = 'disappearing'
                    notification['disappear_start'] = current_time
            
            elif notification['state'] == 'disappearing':
                # Fade out over 0.5 seconds
                fade_elapsed = current_time - notification['disappear_start']
                if fade_elapsed < 0.5:
                    notification['alpha'] = int(255 * (1 - fade_elapsed / 0.5))
                else:
                    self.notifications.remove(notification)
    
    def draw_notifications(self, screen):
        """Draw achievement notifications"""
        if not self.notifications:
            return
            
        notification_font = pygame.font.Font(None, 32)
        desc_font = pygame.font.Font(None, 24)
        
        for i, notification in enumerate(self.notifications):
            # Position notifications vertically stacked
            y = 50 + i * 120
            x = WINDOW_WIDTH - 350
            
            # Create semi-transparent background
            notification_surface = pygame.Surface((340, 100))
            notification_surface.set_alpha(notification['alpha'])
            notification_surface.fill((20, 20, 20))
            
            # Draw border
            border_color = (255, 215, 0) if notification['alpha'] > 200 else (200, 200, 0)
            pygame.draw.rect(notification_surface, border_color, notification_surface.get_rect(), 3)
            
            # Draw achievement unlocked text
            unlock_text = notification_font.render(localization.get_text('achievement_unlocked'), True, (255, 215, 0))
            notification_surface.blit(unlock_text, (10, 10))
            
            # Draw icon and title
            icon_text = notification_font.render(notification['icon'], True, WHITE)
            notification_surface.blit(icon_text, (10, 35))
            
            title_text = notification_font.render(notification['title'], True, WHITE)
            notification_surface.blit(title_text, (50, 35))
            
            # Draw description
            desc_text = desc_font.render(notification['description'], True, (200, 200, 200))
            notification_surface.blit(desc_text, (10, 65))
            
            screen.blit(notification_surface, (x, y))
    
    def reset_food_streak(self):
        """Reset food streak counter (called on obstacle hit)"""
        self.session_stats['food_streak'] = 0

# Global instances
localization = Localization()
settings = Settings()
records_manager = RecordsManager()
achievements_manager = AchievementsManager()

class GameState(Enum):
    MAIN_MENU = "main_menu"
    PLAYING = "playing"
    GAME_OVER = "game_over"
    SETTINGS = "settings"
    RECORDS = "records"
    ACHIEVEMENTS = "achievements"

class GameMode(Enum):
    CLASSIC = "classic"
    TIME_ATTACK = "time_attack"
    CHALLENGE = "challenge"
    SPEEDRUN = "speedrun"
    MAZE = "maze"

# Initialize settings to get window dimensions
localization.set_language(settings.get('language'))
WINDOW_WIDTH, WINDOW_HEIGHT, CELL_SIZE = settings.get_field_dimensions()
CELL_NUMBER_X = WINDOW_WIDTH // CELL_SIZE
CELL_NUMBER_Y = WINDOW_HEIGHT // CELL_SIZE

BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)

from pygame.math import Vector2

class Snake:
    def __init__(self):
        self.body = [Vector2(5, 10), Vector2(4, 10), Vector2(3, 10)]
        self.direction = Vector2(1, 0)
        self.new_block = False
        
    def draw_snake(self, screen, ghost_mode=False):
        for block in self.body:
            x_pos = int(block.x * CELL_SIZE)
            y_pos = int(block.y * CELL_SIZE)
            block_rect = pygame.Rect(x_pos, y_pos, CELL_SIZE, CELL_SIZE)
            
            if ghost_mode:
                # Полупрозрачный зеленый с белой границей
                ghost_surface = pygame.Surface((CELL_SIZE, CELL_SIZE))
                ghost_surface.set_alpha(128)  # 50% прозрачность
                ghost_surface.fill(GREEN)
                screen.blit(ghost_surface, block_rect)
                pygame.draw.rect(screen, WHITE, block_rect, 2)
            else:
                pygame.draw.rect(screen, GREEN, block_rect)
            
    def move_snake(self):
        if self.new_block:
            body_copy = self.body[:]
            body_copy.insert(0, body_copy[0] + self.direction)
            self.body = body_copy[:]
            self.new_block = False
        else:
            body_copy = self.body[:-1]
            body_copy.insert(0, body_copy[0] + self.direction)
            self.body = body_copy[:]
            
    def add_block(self):
        self.new_block = True
        
    def play_crunch_sound(self):
        pass

    def check_collision(self):
        for block in self.body[1:]:
            if block == self.body[0]:
                return True
        return False
        
    def handle_screen_wrap(self):
        if self.body[0].x < 0:
            self.body[0].x = CELL_NUMBER_X - 1
        elif self.body[0].x >= CELL_NUMBER_X:
            self.body[0].x = 0
        if self.body[0].y < 0:
            self.body[0].y = CELL_NUMBER_Y - 1
        elif self.body[0].y >= CELL_NUMBER_Y:
            self.body[0].y = 0

class Food:
    def __init__(self, game=None):
        self.game = game
        self.randomize()
        
    def draw_food(self, screen):
        food_rect = pygame.Rect(int(self.pos.x * CELL_SIZE), int(self.pos.y * CELL_SIZE), CELL_SIZE, CELL_SIZE)
        pygame.draw.rect(screen, RED, food_rect)
        
    def randomize(self):
        max_attempts = 100
        for _ in range(max_attempts):
            self.pos = Vector2(random.randint(0, CELL_NUMBER_X - 1), random.randint(0, CELL_NUMBER_Y - 1))
            if self.is_position_valid():
                break

    def is_position_valid(self):
        if not self.game:
            return True
            
        for block in self.game.snake.body:
            if block == self.pos:
                return False
                
        for obstacle in self.game.obstacles:
            for obstacle_block in obstacle.blocks:
                if obstacle_block == self.pos:
                    return False
                    
        return True

class Obstacle:
    def __init__(self):
        self.blocks = []
        self.obstacle_type = None
        self.is_moving = False
        self.direction = Vector2(0, 0)
        self.move_timer = 0
        self.move_distance = 0
        self.original_pos = None
        self.generate_obstacle()
        
    def generate_obstacle(self):
        rand = random.random()
        if rand < 0.15:  # 15% движущиеся
            self.obstacle_type = 'moving_wall'
        elif rand < 0.50:  # 35% L-образные (15% + 35% = 50%)
            self.obstacle_type = 'L_shape'
        else:  # 50% прямые стены
            self.obstacle_type = 'straight_wall'
        
        size = random.randint(5, 17)
        
        if self.obstacle_type == 'L_shape':
            self.generate_l_shape(size)
        elif self.obstacle_type == 'moving_wall':
            size = min(5, size)
            self.generate_moving_wall(size)
        else:
            self.generate_straight_wall(size)
            
    def generate_l_shape(self, size):
        max_attempts = 100
        for _ in range(max_attempts):
            start_x = random.randint(2, CELL_NUMBER_X - 10)
            start_y = random.randint(2, CELL_NUMBER_Y - 10)
            
            arm1_length = size // 2
            arm2_length = size - arm1_length
            
            self.blocks = []
            
            orientation = random.randint(0, 3)
            
            if orientation == 0:  # ┌
                for i in range(arm1_length):
                    self.blocks.append(Vector2(start_x + i, start_y))
                for i in range(1, arm2_length):
                    self.blocks.append(Vector2(start_x, start_y + i))
            elif orientation == 1:  # ┐
                for i in range(arm1_length):
                    self.blocks.append(Vector2(start_x - i, start_y))
                for i in range(1, arm2_length):
                    self.blocks.append(Vector2(start_x, start_y + i))
            elif orientation == 2:  # └
                for i in range(arm1_length):
                    self.blocks.append(Vector2(start_x + i, start_y))
                for i in range(1, arm2_length):
                    self.blocks.append(Vector2(start_x, start_y - i))
            else:  # ┘
                for i in range(arm1_length):
                    self.blocks.append(Vector2(start_x - i, start_y))
                for i in range(1, arm2_length):
                    self.blocks.append(Vector2(start_x, start_y - i))
                    
            if all(0 <= block.x < CELL_NUMBER_X and 0 <= block.y < CELL_NUMBER_Y for block in self.blocks):
                break
                
    def generate_straight_wall(self, size):
        max_attempts = 100
        for _ in range(max_attempts):
            # Только горизонтально или вертикально
            is_horizontal = random.choice([True, False])
            
            if is_horizontal:  # Горизонтально
                start_x = random.randint(0, CELL_NUMBER_X - size)
                start_y = random.randint(0, CELL_NUMBER_Y - 1)
                self.blocks = [Vector2(start_x + i, start_y) for i in range(size)]
            else:  # Вертикально
                start_x = random.randint(0, CELL_NUMBER_X - 1)
                start_y = random.randint(0, CELL_NUMBER_Y - size)
                self.blocks = [Vector2(start_x, start_y + i) for i in range(size)]
                
            if all(0 <= block.x < CELL_NUMBER_X and 0 <= block.y < CELL_NUMBER_Y for block in self.blocks):
                break
                
    def generate_moving_wall(self, size):
        max_attempts = 100
        for _ in range(max_attempts):
            is_horizontal = random.choice([True, False])
            
            if is_horizontal:
                start_x = random.randint(5, CELL_NUMBER_X - size - 5)
                start_y = random.randint(0, CELL_NUMBER_Y - 1)
                self.blocks = [Vector2(start_x + i, start_y) for i in range(size)]
                self.direction = Vector2(random.choice([-1, 1]), 0)
            else:
                start_x = random.randint(0, CELL_NUMBER_X - 1)
                start_y = random.randint(5, CELL_NUMBER_Y - size - 5)
                self.blocks = [Vector2(start_x, start_y + i) for i in range(size)]
                self.direction = Vector2(0, random.choice([-1, 1]))
                
            if all(0 <= block.x < CELL_NUMBER_X and 0 <= block.y < CELL_NUMBER_Y for block in self.blocks):
                self.is_moving = True
                self.move_distance = random.randint(3, 5)
                self.original_pos = self.blocks[0].copy()
                break
                
    def update_movement(self, delta_time):
        if not self.is_moving:
            return
            
        self.move_timer += delta_time
        
        # Movement speed based on game speed setting
        move_interval = max(500, 1500 - settings.get_game_speed() * 5)  # Faster obstacles with faster game
        
        if self.move_timer >= move_interval:
            self.move_timer = 0
            
            # Проверяем, можем ли двигаться
            new_blocks = []
            can_move = True
            
            for block in self.blocks:
                new_pos = block + self.direction
                if new_pos.x < 0 or new_pos.x >= CELL_NUMBER_X or new_pos.y < 0 or new_pos.y >= CELL_NUMBER_Y:
                    can_move = False
                    break
                new_blocks.append(new_pos)
                
            # Проверяем расстояние от исходной позиции
            if can_move:
                distance_moved = abs(new_blocks[0].x - self.original_pos.x) + abs(new_blocks[0].y - self.original_pos.y)
                if distance_moved >= self.move_distance:
                    can_move = False
                
            if can_move:
                self.blocks = new_blocks
            else:
                # Поворачиваем направление и обновляем исходную позицию
                self.direction = -self.direction
                self.original_pos = self.blocks[0].copy()
                
    def draw_obstacle(self, screen):
        for block in self.blocks:
            x_pos = int(block.x * CELL_SIZE)
            y_pos = int(block.y * CELL_SIZE)
            block_rect = pygame.Rect(x_pos, y_pos, CELL_SIZE, CELL_SIZE)
            
            if self.obstacle_type == 'L_shape':
                pygame.draw.rect(screen, BLUE, block_rect)  # Синий цвет
            elif self.obstacle_type == 'moving_wall':
                pygame.draw.rect(screen, (128, 0, 128), block_rect)  # Purple
                
                # Стрелки направления
                center_x = x_pos + CELL_SIZE // 2
                center_y = y_pos + CELL_SIZE // 2
                arrow_size = 4
                
                if self.direction.x > 0:  # Вправо
                    points = [(center_x - arrow_size, center_y - arrow_size), 
                             (center_x + arrow_size, center_y), 
                             (center_x - arrow_size, center_y + arrow_size)]
                elif self.direction.x < 0:  # Влево
                    points = [(center_x + arrow_size, center_y - arrow_size), 
                             (center_x - arrow_size, center_y), 
                             (center_x + arrow_size, center_y + arrow_size)]
                elif self.direction.y > 0:  # Вниз
                    points = [(center_x - arrow_size, center_y - arrow_size), 
                             (center_x, center_y + arrow_size), 
                             (center_x + arrow_size, center_y - arrow_size)]
                else:  # Вверх
                    points = [(center_x - arrow_size, center_y + arrow_size), 
                             (center_x, center_y - arrow_size), 
                             (center_x + arrow_size, center_y + arrow_size)]
                             
                pygame.draw.polygon(screen, WHITE, points)
            else:  # straight_wall
                pygame.draw.rect(screen, BLUE, block_rect)

class PowerUp:
    def __init__(self, game=None):
        self.game = game
        self.pos = Vector2(0, 0)
        self.type = None
        self.color = WHITE
        self.border_color = WHITE
        self.spawn_chance = 0.01
        self.pulse_timer = 0
        self.generate_powerup()

    def generate_powerup(self):
        types = ['speed', 'shield', 'super_food', 'bomb', 'star']
        self.type = random.choice(types)
        
        colors = {
            'speed': ((255, 255, 0), (255, 255, 255)),      # Yellow Circle - желтый с белой границей
            'shield': ((0, 255, 255), (255, 255, 255)),     # Cyan Circle - голубой с белой границей  
            'super_food': ((255, 0, 255), (255, 255, 255)), # Magenta Circle - пурпурный с белой границей
            'bomb': ((255, 165, 0), (255, 255, 255)),       # Orange Circle - оранжевый с белой границей
            'star': ((255, 255, 255), (255, 255, 255))      # White Star - белый с белой границей
        }
        
        self.color, self.border_color = colors[self.type]
        self.randomize()

    def randomize(self):
        max_attempts = 100
        for _ in range(max_attempts):
            self.pos = Vector2(random.randint(0, CELL_NUMBER_X - 1), random.randint(0, CELL_NUMBER_Y - 1))
            if self.is_position_valid():
                break

    def is_position_valid(self):
        if not self.game:
            return True
            
        for block in self.game.snake.body:
            if block == self.pos:
                return False
                
        if self.pos == self.game.food.pos:
            return False
            
        for obstacle in self.game.obstacles:
            for obstacle_block in obstacle.blocks:
                if obstacle_block == self.pos:
                    return False
                    
        return True

    def draw_powerup(self, screen):
        self.pulse_timer += 0.1
        pulse_factor = 0.8 + 0.2 * abs(pygame.math.Vector2(1, 0).rotate(self.pulse_timer * 180).x)
        
        x_pos = int(self.pos.x * CELL_SIZE)
        y_pos = int(self.pos.y * CELL_SIZE)
        
        center_x = x_pos + CELL_SIZE // 2
        center_y = y_pos + CELL_SIZE // 2
        radius = int((CELL_SIZE // 2 - 2) * pulse_factor)
        
        # Эффект свечения
        glow_radius = radius + 5
        glow_surface = pygame.Surface((glow_radius * 2, glow_radius * 2))
        glow_surface.set_alpha(50)
        pygame.draw.circle(glow_surface, self.color, (glow_radius, glow_radius), glow_radius)
        screen.blit(glow_surface, (center_x - glow_radius, center_y - glow_radius))
        
        if self.type == 'star':
            # Рисуем 10-конечную звезду
            points = []
            for i in range(10):
                angle = i * 36  # 360 / 10
                if i % 2 == 0:
                    # Внешние точки
                    r = radius
                else:
                    # Внутренние точки
                    r = radius // 2
                    
                x = center_x + r * pygame.math.Vector2(1, 0).rotate(angle).x
                y = center_y + r * pygame.math.Vector2(1, 0).rotate(angle).y
                points.append((x, y))
                
            pygame.draw.polygon(screen, self.color, points)
            pygame.draw.polygon(screen, self.border_color, points, 2)
        else:
            # Обычный круг
            pygame.draw.circle(screen, self.color, (center_x, center_y), radius)
            pygame.draw.circle(screen, self.border_color, (center_x, center_y), radius, 3)
            
        # Белый центр для лучшей видимости
        inner_radius = max(2, radius // 3)
        pygame.draw.circle(screen, WHITE, (center_x, center_y), inner_radius)

class Game:
    def __init__(self):
        self.snake = Snake()
        self.obstacles = []
        self.food = Food(self)
        self.powerup = None
        self.score = 0
        self.super_food_count = 0
        self.next_obstacle_score = 3
        self.game_speed = 150
        self.mode = 'classic'
        
        self.active_effects = {
            'speed_boost': {'active': False, 'timer': 0, 'duration': 4000},
            'shield': {'active': False, 'uses': 0},
            'ghost_mode': {'active': False, 'timer': 0, 'duration': 8000}
        }
        
        self.last_update_time = pygame.time.get_ticks()
        
    def update(self):
        self.snake.move_snake()
        self.check_collision()
        self.check_fail()
        self.snake.handle_screen_wrap()
        
        current_time = pygame.time.get_ticks()
        delta_time = current_time - self.last_update_time
        self.last_update_time = current_time
        
        self.update_effects(delta_time)
        
        for obstacle in self.obstacles:
            obstacle.update_movement(delta_time)
            
        self.maybe_spawn_powerup()
        
    def check_collision(self):
        if self.food.pos == self.snake.body[0]:
            self.food.randomize()
            self.snake.add_block()
            self.snake.play_crunch_sound()
            self.score += 1
            
            # Track achievements
            achievements_manager.update_stat('food_eaten')
            achievements_manager.update_stat('food_streak')
            achievements_manager.check_score_achievements(self.score, self.mode)
            
            if self.score >= self.next_obstacle_score and self.mode in ['classic', 'time_attack', 'speedrun']:
                self.add_obstacle()
                self.food.randomize()
                self.next_obstacle_score += 2
                
        if self.powerup and self.powerup.pos == self.snake.body[0]:
            self.activate_powerup(self.powerup.type)
            self.powerup = None
            
            # Track power-up usage
            achievements_manager.update_stat('powerups_used')

    def add_obstacle(self):
        max_attempts = 50
        for attempt in range(max_attempts):
            new_obstacle = Obstacle()
            if self.is_obstacle_valid(new_obstacle):
                self.obstacles.append(new_obstacle)
                if self.food.pos in new_obstacle.blocks:
                    self.food.randomize()
                break

    def is_obstacle_valid(self, obstacle):
        for block in obstacle.blocks:
            for snake_block in self.snake.body:
                if block == snake_block:
                    return False
                    
            if block == self.food.pos:
                return False
                
            for existing_obstacle in self.obstacles:
                for existing_block in existing_obstacle.blocks:
                    if block == existing_block:
                        return False
                        
        return True
                
    def check_fail(self):
        # Check snake self-collision
        if self.snake.check_collision():
            achievements_manager.reset_food_streak()
            return True
        
        return self.check_obstacle_collision()

    def check_obstacle_collision(self):
        if self.active_effects['ghost_mode']['active']:
            # Pass through obstacle - track for achievement
            for obstacle in self.obstacles:
                for block in obstacle.blocks:
                    if block == self.snake.body[0]:
                        achievements_manager.update_stat('obstacles_passed')
            return False
            
        for obstacle in self.obstacles:
            for block in obstacle.blocks:
                if block == self.snake.body[0]:
                    if self.active_effects['shield']['active'] and self.active_effects['shield']['uses'] > 0:
                        # Shield blocks collision - track for achievement
                        achievements_manager.update_stat('shield_blocks')
                        self.active_effects['shield']['uses'] -= 1
                        if self.active_effects['shield']['uses'] == 0:
                            self.active_effects['shield']['active'] = False
                        self.active_effects['ghost_mode']['active'] = True
                        self.active_effects['ghost_mode']['timer'] = 2000
                        achievements_manager.reset_food_streak()
                        return False
                    else:
                        # Regular collision - reset food streak
                        achievements_manager.reset_food_streak()
                        return True
        return False

    def maybe_spawn_powerup(self):
        if not self.powerup and random.random() < 0.01:
            self.powerup = PowerUp(self)

    def activate_powerup(self, powerup_type):
        if powerup_type == 'speed':
            self.active_effects['speed_boost']['active'] = True
            self.active_effects['speed_boost']['timer'] = self.active_effects['speed_boost']['duration']
            
        elif powerup_type == 'shield':
            self.active_effects['shield']['active'] = True
            self.active_effects['shield']['uses'] = 1
            
        elif powerup_type == 'super_food':
            self.super_food_count += 1
            
        elif powerup_type == 'bomb':
            self.destroy_nearest_obstacle()
            
        elif powerup_type == 'star':
            self.active_effects['ghost_mode']['active'] = True
            self.active_effects['ghost_mode']['timer'] = self.active_effects['ghost_mode']['duration']

    def destroy_nearest_obstacle(self):
        if not self.obstacles:
            return
            
        snake_head = self.snake.body[0]
        nearest_obstacle = None
        min_distance = float('inf')
        
        for obstacle in self.obstacles:
            for block in obstacle.blocks:
                distance = abs(block.x - snake_head.x) + abs(block.y - snake_head.y)
                if distance < min_distance:
                    min_distance = distance
                    nearest_obstacle = obstacle
                    break
                    
        if nearest_obstacle:
            self.obstacles.remove(nearest_obstacle)

    def update_effects(self, delta_time):
        for effect_name, effect_data in self.active_effects.items():
            if effect_data['active'] and 'timer' in effect_data:
                # Track time for achievements (convert delta_time from ms to seconds)
                if effect_name == 'ghost_mode':
                    achievements_manager.update_stat('ghost_time', delta_time / 1000.0)
                elif effect_name == 'speed':
                    achievements_manager.update_stat('speed_time', delta_time / 1000.0)
                
                effect_data['timer'] -= delta_time
                if effect_data['timer'] <= 0:
                    effect_data['active'] = False
                    effect_data['timer'] = 0

    def draw_elements(self, screen):
        self.draw_grass(screen)
        self.food.draw_food(screen)
        
        for obstacle in self.obstacles:
            obstacle.draw_obstacle(screen)
            
        if self.powerup:
            self.powerup.draw_powerup(screen)
            
        self.snake.draw_snake(screen, self.active_effects['ghost_mode']['active'])
        
        self.draw_score(screen)
        self.draw_effects(screen)
        
    def draw_grass(self, screen):
        dark_blue = (25, 25, 60)
        black = (0, 0, 0)
        for row in range(CELL_NUMBER_Y):
            if row % 2 == 0:
                for col in range(CELL_NUMBER_X):
                    if col % 2 == 1:
                        grass_rect = pygame.Rect(col * CELL_SIZE, row * CELL_SIZE, CELL_SIZE, CELL_SIZE)
                        pygame.draw.rect(screen, dark_blue, grass_rect)
            else:
                for col in range(CELL_NUMBER_X):
                    if col % 2 == 0:
                        grass_rect = pygame.Rect(col * CELL_SIZE, row * CELL_SIZE, CELL_SIZE, CELL_SIZE)
                        pygame.draw.rect(screen, black, grass_rect)
                        
    def draw_score(self, screen):
        font = pygame.font.Font(None, 36)
        score_text = font.render(f'{localization.get_text("score")}: {self.score}', True, WHITE)
        score_rect = score_text.get_rect(center=(100, 30))
        screen.blit(score_text, score_rect)
        
        if self.super_food_count > 0:
            super_font = pygame.font.Font(None, 24)
            super_text = super_font.render(f'{localization.get_text("super_food")}: {self.super_food_count}', True, (255, 0, 255))
            screen.blit(super_text, (200, 35))

    def draw_effects(self, screen):
        y_offset = 70
        font = pygame.font.Font(None, 24)
        
        if self.active_effects['speed_boost']['active']:
            time_left = self.active_effects['speed_boost']['timer'] / 1000
            text = font.render(f'{localization.get_text("speed_boost")}: {time_left:.1f}{localization.get_text("seconds")}', True, (255, 255, 0))
            screen.blit(text, (10, y_offset))
            y_offset += 25
            
        if self.active_effects['shield']['active']:
            uses_left = self.active_effects['shield']['uses']
            text = font.render(f'{localization.get_text("shield")}: {uses_left} {localization.get_text("uses")}', True, (0, 255, 255))
            screen.blit(text, (10, y_offset))
            y_offset += 25
            
        if self.active_effects['ghost_mode']['active']:
            time_left = self.active_effects['ghost_mode']['timer'] / 1000
            text = font.render(f'{localization.get_text("ghost_mode")}: {time_left:.1f}{localization.get_text("seconds")}', True, (128, 128, 128))
            screen.blit(text, (10, y_offset))
            y_offset += 25

    def game_over(self, game_time=None):
        # Calculate final score
        bonus_points = self.super_food_count * 3
        total_score = self.score + bonus_points
        
        # Save record
        is_new_record = records_manager.add_record(self.mode, total_score, game_time)
        
        screen = pygame.display.get_surface()
        font = pygame.font.Font(None, 72)
        medium_font = pygame.font.Font(None, 48)
        small_font = pygame.font.Font(None, 36)
        
        game_over_text = font.render(localization.get_text('game_over'), True, WHITE)
        base_score_text = medium_font.render(f'{localization.get_text("base_score")}: {self.score}', True, WHITE)
        
        screen.fill(BLACK)
        y_offset = WINDOW_HEIGHT//2 - 180  # Start higher to fit new record message
        
        # New record notification
        if is_new_record:
            new_record_text = medium_font.render(localization.get_text('new_record'), True, (255, 215, 0))
            new_record_rect = new_record_text.get_rect(center=(WINDOW_WIDTH//2, y_offset))
            screen.blit(new_record_text, new_record_rect)
            y_offset += 50
        
        screen.blit(game_over_text, (WINDOW_WIDTH//2 - game_over_text.get_width()//2, y_offset))
        y_offset += 80
        
        screen.blit(base_score_text, (WINDOW_WIDTH//2 - base_score_text.get_width()//2, y_offset))
        y_offset += 50
        
        if self.super_food_count > 0:
            super_text = small_font.render(f'{localization.get_text("super_food")}: {self.super_food_count} × 3 = {bonus_points} {localization.get_text("points")}', True, (255, 0, 255))
            screen.blit(super_text, (WINDOW_WIDTH//2 - super_text.get_width()//2, y_offset))
            y_offset += 40
            
            total_text = medium_font.render(f'{localization.get_text("total")}: {total_score}', True, (255, 255, 0))
            screen.blit(total_text, (WINDOW_WIDTH//2 - total_text.get_width()//2, y_offset))
            y_offset += 60
        else:
            y_offset += 60
            
        restart_text = small_font.render(localization.get_text('restart_hint'), True, WHITE)
        screen.blit(restart_text, (WINDOW_WIDTH//2 - restart_text.get_width()//2, y_offset))
        pygame.display.update()

class MenuButton:
    def __init__(self, x, y, width, height, text, color=(80, 80, 80), hover_color=(120, 120, 120), text_color=WHITE, adaptive_width=False, min_width=None, padding=20):
        self.original_width = width
        self.min_width = min_width or width
        self.padding = padding
        self.adaptive_width = adaptive_width
        self.text = text
        self.color = color
        self.hover_color = hover_color
        self.text_color = text_color
        self.is_hovered = False
        self.font = pygame.font.Font(None, 36)
        
        # Calculate adaptive width if enabled
        if self.adaptive_width:
            text_width = self.font.size(text)[0]
            calculated_width = max(text_width + self.padding * 2, self.min_width)
            self.rect = pygame.Rect(x, y, calculated_width, height)
        else:
            self.rect = pygame.Rect(x, y, width, height)
        
    def update(self, mouse_pos):
        self.is_hovered = self.rect.collidepoint(mouse_pos)
        
    def draw(self, screen):
        color = self.hover_color if self.is_hovered else self.color
        pygame.draw.rect(screen, color, self.rect)
        pygame.draw.rect(screen, WHITE, self.rect, 2)
        
        text_surface = self.font.render(self.text, True, self.text_color)
        text_rect = text_surface.get_rect(center=self.rect.center)
        screen.blit(text_surface, text_rect)
        
    def is_clicked(self, mouse_pos, mouse_click):
        return self.rect.collidepoint(mouse_pos) and mouse_click
    
    def update_text(self, new_text):
        """Update button text and recalculate size if adaptive"""
        self.text = new_text
        if self.adaptive_width:
            text_width = self.font.size(new_text)[0]
            calculated_width = max(text_width + self.padding * 2, self.min_width)
            # Keep the same x position, just change width
            self.rect.width = calculated_width

class SettingsMenu:
    def __init__(self):
        self.title_font = pygame.font.Font(None, 72)
        self.label_font = pygame.font.Font(None, 36)
        self.value_font = pygame.font.Font(None, 32)
        
        # Settings positions
        self.center_x = WINDOW_WIDTH // 2
        self.start_y = 150
        self.item_height = 80
        
        # Language setting
        self.language_y = self.start_y
        self.language_buttons = self._create_language_buttons()
        
        # Field size setting
        self.field_size_y = self.start_y + self.item_height * 1
        self.field_size_buttons = self._create_field_size_buttons()
        
        # Game speed setting
        self.speed_y = self.start_y + self.item_height * 2
        self.speed_buttons = self._create_speed_buttons()
        
        # Control buttons with adaptive width
        self.apply_button = MenuButton(self.center_x - 60, self.start_y + self.item_height * 4, 120, 50, 
                                     localization.get_text('apply'), (50, 150, 50), (70, 200, 70),
                                     adaptive_width=True, min_width=120, padding=20)
        self.back_button = MenuButton(50, WINDOW_HEIGHT - 80, 120, 50, 
                                    localization.get_text('back'), (150, 50, 50), (200, 70, 70),
                                    adaptive_width=True, min_width=120, padding=20)
        
        # Temporary settings (applied only when Apply is pressed)
        self.temp_settings = {
            'language': settings.get('language'),
            'field_size': settings.get('field_size'),
            'game_speed': settings.get('game_speed')
        }
        
    def _create_language_buttons(self):
        buttons = {}
        button_height = 40
        button_spacing = 15
        min_button_width = 100
        
        languages = [('en', 'english'), ('ru', 'russian'), ('lv', 'latvian')]
        
        # Create buttons with adaptive width
        temp_buttons = []
        for code, key in languages:
            button = MenuButton(0, self.language_y + 30, min_button_width, button_height, 
                              localization.get_text(key), (60, 60, 60), (100, 100, 100),
                              adaptive_width=True, min_width=min_button_width, padding=15)
            temp_buttons.append((code, button))
        
        # Calculate total width and center the buttons
        total_width = sum(button.rect.width for _, button in temp_buttons) + button_spacing * (len(temp_buttons) - 1)
        start_x = self.center_x - total_width // 2
        
        # Position buttons
        current_x = start_x
        for code, button in temp_buttons:
            button.rect.x = current_x
            buttons[code] = button
            current_x += button.rect.width + button_spacing
        
        return buttons
        
    def _create_field_size_buttons(self):
        buttons = {}
        button_height = 40
        button_spacing = 15
        min_button_width = 100
        
        sizes = ['small', 'medium', 'large']
        
        # Create buttons with adaptive width
        temp_buttons = []
        for size in sizes:
            button = MenuButton(0, self.field_size_y + 30, min_button_width, button_height, 
                              localization.get_text(size), (60, 60, 60), (100, 100, 100),
                              adaptive_width=True, min_width=min_button_width, padding=15)
            temp_buttons.append((size, button))
        
        # Calculate total width and center the buttons
        total_width = sum(button.rect.width for _, button in temp_buttons) + button_spacing * (len(temp_buttons) - 1)
        start_x = self.center_x - total_width // 2
        
        # Position buttons
        current_x = start_x
        for size, button in temp_buttons:
            button.rect.x = current_x
            buttons[size] = button
            current_x += button.rect.width + button_spacing
        
        return buttons
        
    def _create_speed_buttons(self):
        buttons = {}
        button_height = 40
        button_spacing = 12
        min_button_width = 80
        
        speeds = ['slow', 'normal', 'fast', 'very_fast']
        
        # Create buttons with adaptive width
        temp_buttons = []
        for speed in speeds:
            button = MenuButton(0, self.speed_y + 30, min_button_width, button_height, 
                              localization.get_text(speed), (60, 60, 60), (100, 100, 100),
                              adaptive_width=True, min_width=min_button_width, padding=12)
            temp_buttons.append((speed, button))
        
        # Calculate total width and center the buttons
        total_width = sum(button.rect.width for _, button in temp_buttons) + button_spacing * (len(temp_buttons) - 1)
        start_x = self.center_x - total_width // 2
        
        # Position buttons
        current_x = start_x
        for speed, button in temp_buttons:
            button.rect.x = current_x
            buttons[speed] = button
            current_x += button.rect.width + button_spacing
        
        return buttons
        
    def update(self, mouse_pos):
        for button in self.language_buttons.values():
            button.update(mouse_pos)
        for button in self.field_size_buttons.values():
            button.update(mouse_pos)
        for button in self.speed_buttons.values():
            button.update(mouse_pos)
        self.apply_button.update(mouse_pos)
        self.back_button.update(mouse_pos)
        
    def draw(self, screen):
        screen.fill(BLACK)
        
        # Title
        title_text = self.title_font.render(localization.get_text('settings'), True, WHITE)
        title_rect = title_text.get_rect(center=(self.center_x, 80))
        screen.blit(title_text, title_rect)
        
        # Language setting
        lang_label = self.label_font.render(localization.get_text('language'), True, WHITE)
        screen.blit(lang_label, (50, self.language_y))
        for code, button in self.language_buttons.items():
            # Highlight current selection
            if code == self.temp_settings['language']:
                button.color = (100, 100, 150)
                button.hover_color = (130, 130, 180)
            else:
                button.color = (60, 60, 60)
                button.hover_color = (100, 100, 100)
            button.draw(screen)
            
        # Field size setting
        size_label = self.label_font.render(localization.get_text('field_size'), True, WHITE)
        screen.blit(size_label, (50, self.field_size_y))
        for size, button in self.field_size_buttons.items():
            # Highlight current selection
            if size == self.temp_settings['field_size']:
                button.color = (100, 100, 150)
                button.hover_color = (130, 130, 180)
            else:
                button.color = (60, 60, 60)
                button.hover_color = (100, 100, 100)
            button.draw(screen)
            
        # Speed setting
        speed_label = self.label_font.render(localization.get_text('game_speed'), True, WHITE)
        screen.blit(speed_label, (50, self.speed_y))
        for speed, button in self.speed_buttons.items():
            # Highlight current selection
            if speed == self.temp_settings['game_speed']:
                button.color = (100, 100, 150)
                button.hover_color = (130, 130, 180)
            else:
                button.color = (60, 60, 60)
                button.hover_color = (100, 100, 100)
            button.draw(screen)
            
        # Control buttons
        self.apply_button.draw(screen)
        self.back_button.draw(screen)
        
        # Note about restart
        if (self.temp_settings['field_size'] != settings.get('field_size')):
            note_text = self.value_font.render("Note: Field size changes require restart", True, (255, 255, 0))
            note_rect = note_text.get_rect(center=(self.center_x, self.start_y + self.item_height * 3.5))
            screen.blit(note_text, note_rect)
        
    def handle_click(self, mouse_pos, mouse_click):
        if not mouse_click:
            return None
            
        # Language buttons
        for code, button in self.language_buttons.items():
            if button.is_clicked(mouse_pos, mouse_click):
                self.temp_settings['language'] = code
                # Update button texts immediately for preview
                localization.set_language(code)
                self._update_button_texts()
                return None
                
        # Field size buttons
        for size, button in self.field_size_buttons.items():
            if button.is_clicked(mouse_pos, mouse_click):
                self.temp_settings['field_size'] = size
                return None
                
        # Speed buttons
        for speed, button in self.speed_buttons.items():
            if button.is_clicked(mouse_pos, mouse_click):
                self.temp_settings['game_speed'] = speed
                return None
                
        # Control buttons
        if self.apply_button.is_clicked(mouse_pos, mouse_click):
            return 'apply'
        if self.back_button.is_clicked(mouse_pos, mouse_click):
            return 'back'
            
        return None
        
    def _update_button_texts(self):
        # Recreate all buttons with new language texts and adaptive sizing
        self.language_buttons = self._create_language_buttons()
        self.field_size_buttons = self._create_field_size_buttons()
        self.speed_buttons = self._create_speed_buttons()
        
        # Update control buttons
        self.apply_button.update_text(localization.get_text('apply'))
        # Recenter apply button based on new width
        self.apply_button.rect.x = self.center_x - self.apply_button.rect.width // 2
        
        self.back_button.update_text(localization.get_text('back'))
            
    def apply_settings(self):
        # Check if field size changed
        field_size_changed = self.temp_settings['field_size'] != settings.get('field_size')
        
        # Apply all temporary settings
        for key, value in self.temp_settings.items():
            settings.set(key, value)
        
        # Update localization
        localization.set_language(settings.get('language'))
        
        return field_size_changed
        
    def cancel_changes(self):
        # Revert language to saved setting
        localization.set_language(settings.get('language'))
        # Reset temporary settings
        self.temp_settings = {
            'language': settings.get('language'),
            'field_size': settings.get('field_size'),
            'game_speed': settings.get('game_speed')
        }
        self._update_button_texts()

class RecordsMenu:
    def __init__(self):
        self.title_font = pygame.font.Font(None, 72)
        self.mode_font = pygame.font.Font(None, 48)
        self.header_font = pygame.font.Font(None, 32)
        self.record_font = pygame.font.Font(None, 28)
        self.no_records_font = pygame.font.Font(None, 24)
        
        # Back button with adaptive width
        self.back_button = MenuButton(50, WINDOW_HEIGHT - 80, 120, 50, 
                                    localization.get_text('back'), (150, 50, 50), (200, 70, 70),
                                    adaptive_width=True, min_width=120, padding=20)
        
        # Mode selection buttons
        self.mode_buttons = self._create_mode_buttons()
        self.selected_mode = 'classic'
        
    def _create_mode_buttons(self):
        buttons = {}
        button_height = 40
        button_spacing = 15
        min_button_width = 120
        
        modes = ['classic', 'time_attack', 'speedrun', 'maze', 'challenge']
        
        # Create buttons with adaptive width
        temp_buttons = []
        for mode in modes:
            button = MenuButton(0, 150, min_button_width, button_height, 
                              localization.get_text(mode), (60, 60, 60), (100, 100, 100),
                              adaptive_width=True, min_width=min_button_width, padding=15)
            temp_buttons.append((mode, button))
        
        # Calculate total width and center the buttons
        total_width = sum(button.rect.width for _, button in temp_buttons) + button_spacing * (len(temp_buttons) - 1)
        start_x = (WINDOW_WIDTH - total_width) // 2
        
        # Position buttons
        current_x = start_x
        for mode, button in temp_buttons:
            button.rect.x = current_x
            buttons[mode] = button
            current_x += button.rect.width + button_spacing
        
        return buttons
        
    def update(self, mouse_pos):
        self.back_button.update(mouse_pos)
        for button in self.mode_buttons.values():
            button.update(mouse_pos)
            
    def draw(self, screen):
        screen.fill(BLACK)
        
        # Title
        title_text = self.title_font.render(localization.get_text('records'), True, WHITE)
        title_rect = title_text.get_rect(center=(WINDOW_WIDTH // 2, 80))
        screen.blit(title_text, title_rect)
        
        # Mode buttons
        for mode, button in self.mode_buttons.items():
            # Highlight selected mode
            if mode == self.selected_mode:
                button.color = (100, 100, 150)
                button.hover_color = (130, 130, 180)
            else:
                button.color = (60, 60, 60)
                button.hover_color = (100, 100, 100)
            button.draw(screen)
        
        # Records for selected mode
        self._draw_mode_records(screen, self.selected_mode)
        
        # Back button
        self.back_button.draw(screen)
        
    def _draw_mode_records(self, screen, mode):
        records = records_manager.get_records(mode)
        
        # Mode title
        mode_title = self.mode_font.render(localization.get_text(mode), True, GREEN)
        mode_rect = mode_title.get_rect(center=(WINDOW_WIDTH // 2, 220))
        screen.blit(mode_title, mode_rect)
        
        if not records:
            # No records message
            no_records_text = self.no_records_font.render(localization.get_text('no_records'), True, (128, 128, 128))
            no_records_rect = no_records_text.get_rect(center=(WINDOW_WIDTH // 2, 300))
            screen.blit(no_records_text, no_records_rect)
            return
        
        # Headers
        y_start = 280
        header_y = y_start
        
        # Position headers
        rank_x = WINDOW_WIDTH // 2 - 200
        score_x = WINDOW_WIDTH // 2 - 50
        date_x = WINDOW_WIDTH // 2 + 100
        time_x = WINDOW_WIDTH // 2 + 250
        
        # Draw headers
        rank_header = self.header_font.render("#", True, WHITE)
        screen.blit(rank_header, (rank_x, header_y))
        
        score_header = self.header_font.render(localization.get_text('score'), True, WHITE)
        screen.blit(score_header, (score_x, header_y))
        
        date_header = self.header_font.render(localization.get_text('date'), True, WHITE)
        screen.blit(date_header, (date_x, header_y))
        
        if mode in ['speedrun', 'time_attack']:
            time_header = self.header_font.render(localization.get_text('time'), True, WHITE)
            screen.blit(time_header, (time_x, header_y))
        
        # Draw records
        for i, record in enumerate(records):
            y = header_y + 50 + i * 40
            
            # Rank
            rank_color = [(255, 215, 0), (192, 192, 192), (205, 127, 50)][i]  # Gold, Silver, Bronze
            rank_text = self.record_font.render(f"{i + 1}.", True, rank_color)
            screen.blit(rank_text, (rank_x, y))
            
            # Score
            score_text = self.record_font.render(str(record['score']), True, WHITE)
            screen.blit(score_text, (score_x, y))
            
            # Date
            date_parts = record['date'].split(' ')
            date_only = date_parts[0] if len(date_parts) > 0 else record['date']
            time_only = date_parts[1][:5] if len(date_parts) > 1 else ""
            
            date_text = self.record_font.render(date_only, True, WHITE)
            screen.blit(date_text, (date_x, y))
            
            time_text = self.record_font.render(time_only, True, (200, 200, 200))
            screen.blit(time_text, (date_x, y + 20))
            
            # Game time (for speedrun and time_attack)
            if mode in ['speedrun', 'time_attack'] and record.get('time') is not None:
                if mode == 'speedrun':
                    game_time_text = f"{record['time']:.1f}s"
                else:  # time_attack
                    remaining = max(0, 120 - record['time'])
                    game_time_text = f"{remaining:.0f}s left"
                
                time_surface = self.record_font.render(game_time_text, True, WHITE)
                screen.blit(time_surface, (time_x, y))
                
    def handle_click(self, mouse_pos, mouse_click):
        if not mouse_click:
            return None
            
        # Back button
        if self.back_button.is_clicked(mouse_pos, mouse_click):
            return 'back'
            
        # Mode selection buttons
        for mode, button in self.mode_buttons.items():
            if button.is_clicked(mouse_pos, mouse_click):
                self.selected_mode = mode
                return None
                
        return None
    
    def update_language(self):
        # Update button texts when language changes
        self.back_button.update_text(localization.get_text('back'))
        
        # Recreate mode buttons with new language
        self.mode_buttons = self._create_mode_buttons()

class MainMenu:
    def __init__(self):
        self.title_font = pygame.font.Font(None, 96)
        self.subtitle_font = pygame.font.Font(None, 48)
        
        # Main mode buttons with adaptive width
        min_button_width = 400
        button_height = 60
        button_spacing = 20
        start_y = 250
        
        self.buttons = {}
        
        # Create main mode buttons
        mode_configs = [
            ('classic', 'classic_mode'),
            ('time_attack', 'time_attack'),
            ('challenge', 'challenge_mode'),
            ('speedrun', 'speedrun'),
            ('maze', 'maze')
        ]
        
        for i, (mode_key, text_key) in enumerate(mode_configs):
            y = start_y + i * (button_height + button_spacing)
            button = MenuButton(0, y, min_button_width, button_height, 
                              localization.get_text(text_key), (50, 50, 150), (70, 70, 200),
                              adaptive_width=True, min_width=min_button_width, padding=30)
            # Center the button
            button.rect.x = WINDOW_WIDTH//2 - button.rect.width//2
            self.buttons[mode_key] = button
        
        # Bottom buttons with adaptive width
        min_small_width = 140
        small_button_height = 50
        bottom_y = WINDOW_HEIGHT - 80
        
        # Settings button (left)
        settings_button = MenuButton(50, bottom_y, min_small_width, small_button_height, 
                                   localization.get_text('settings'), (100, 100, 50), (130, 130, 70),
                                   adaptive_width=True, min_width=min_small_width, padding=20)
        self.buttons['settings'] = settings_button
        
        # Records button (center-left)
        records_button = MenuButton(250, bottom_y, min_small_width, small_button_height, 
                                  localization.get_text('records'), (50, 100, 50), (70, 130, 70),
                                  adaptive_width=True, min_width=min_small_width, padding=20)
        self.buttons['records'] = records_button
        
        # Achievements button (center-right)
        achievements_button = MenuButton(400, bottom_y, min_small_width, small_button_height, 
                                       localization.get_text('achievements'), (100, 50, 100), (130, 70, 130),
                                       adaptive_width=True, min_width=min_small_width, padding=20)
        self.buttons['achievements'] = achievements_button
        
        # Exit button (right)
        exit_button = MenuButton(0, bottom_y, min_small_width, small_button_height, 
                               localization.get_text('exit'), (150, 50, 50), (200, 70, 70),
                               adaptive_width=True, min_width=min_small_width, padding=20)
        exit_button.rect.x = WINDOW_WIDTH - exit_button.rect.width - 50
        self.buttons['exit'] = exit_button
        
    def update(self, mouse_pos):
        for button in self.buttons.values():
            button.update(mouse_pos)
            
    def draw(self, screen):
        screen.fill(BLACK)
        
        # Заголовок
        title_text = self.title_font.render(localization.get_text('title'), True, GREEN)
        title_rect = title_text.get_rect(center=(WINDOW_WIDTH // 2, 100))
        screen.blit(title_text, title_rect)
        
        # Подзаголовок
        subtitle_text = self.subtitle_font.render(localization.get_text('select_mode'), True, WHITE)
        subtitle_rect = subtitle_text.get_rect(center=(WINDOW_WIDTH // 2, 160))
        screen.blit(subtitle_text, subtitle_rect)
        
        # Кнопки
        for button in self.buttons.values():
            button.draw(screen)
            
    def update_language(self):
        # Recreate all buttons with new language texts and adaptive sizing
        self.__init__()
            
    def handle_click(self, mouse_pos, mouse_click):
        for mode, button in self.buttons.items():
            if button.is_clicked(mouse_pos, mouse_click):
                return mode
        return None

class GameManager:
    def __init__(self):
        self.state = GameState.MAIN_MENU
        self.mode = None
        self.game = None
        self.main_menu = MainMenu()
        self.settings_menu = SettingsMenu()
        self.records_menu = RecordsMenu()
        
        # Таймеры для разных режимов
        self.time_limit = 120  # 2 минуты для time attack
        self.start_time = 0
        self.challenge_tasks = []
        self.speedrun_target = 50
        
    def reset_game(self, mode):
        self.mode = mode
        self.game = Game()
        self.game.mode = mode
        # Apply speed setting
        self.game.game_speed = settings.get_game_speed()
        self.start_time = time.time()
        
        # Initialize achievements tracking for this game session
        achievements_manager.start_game_session(mode)
        
        if mode == 'time_attack':
            self.game.time_limit = self.time_limit
            self.game.start_time = self.start_time
            
        elif mode == 'challenge':
            self.challenge_tasks = [
                {'type': 'eat_food', 'target': 10, 'current': 0, 'completed': False, 'description': 'Eat 10 food'},
                {'type': 'avoid_obstacles', 'target': 1, 'current': 0, 'completed': False, 'description': 'Avoid obstacles'}
            ]
            self.game.challenge_tasks = self.challenge_tasks
            
        elif mode == 'speedrun':
            self.game.speedrun_target = self.speedrun_target
            self.game.start_time = self.start_time
            
        elif mode == 'maze':
            self.setup_maze_level()
            # Перемещаем змейку в безопасную позицию для лабиринта
            self.game.snake.body = [Vector2(10, 15), Vector2(9, 15), Vector2(8, 15)]
            self.game.snake.direction = Vector2(1, 0)
            
    def setup_maze_level(self):
        # Создаем предустановленный лабиринт
        maze_obstacles = []
        
        # Внешние стены
        for x in range(5, CELL_NUMBER_X - 5):
            maze_obstacles.append(Vector2(x, 5))
            maze_obstacles.append(Vector2(x, CELL_NUMBER_Y - 6))
            
        for y in range(5, CELL_NUMBER_Y - 5):
            maze_obstacles.append(Vector2(5, y))
            maze_obstacles.append(Vector2(CELL_NUMBER_X - 6, y))
            
        # Внутренние препятствия
        for x in range(10, 15):
            maze_obstacles.append(Vector2(x, 10))
        for x in range(20, 25):
            maze_obstacles.append(Vector2(x, 12))
        for y in range(8, 12):
            maze_obstacles.append(Vector2(15, y))
            
        # Создаем препятствия в игре
        self.game.obstacles = []
        obstacle = Obstacle()
        obstacle.blocks = maze_obstacles
        obstacle.obstacle_type = 'maze'
        self.game.obstacles.append(obstacle)
        
        # Перегенерируем еду чтобы она не была в стенах
        self.game.food.randomize()
        
    def update(self):
        if self.state == GameState.PLAYING and self.game:
            self.game.update()
            
            # Проверка условий завершения для разных режимов
            if self.mode == 'time_attack':
                elapsed_time = time.time() - self.start_time
                if elapsed_time >= self.time_limit:
                    self.game.game_over(elapsed_time)
                    self.state = GameState.GAME_OVER
                    
            elif self.mode == 'challenge':
                # Обновление задач
                for task in self.challenge_tasks:
                    if task['type'] == 'eat_food':
                        task['current'] = self.game.score
                        if task['current'] >= task['target'] and not task['completed']:
                            task['completed'] = True
                            # Track challenge task completion
                            achievements_manager.update_stat('challenge_tasks_completed')
                            
                # Проверка завершения всех задач
                if all(task['completed'] for task in self.challenge_tasks):
                    elapsed_time = time.time() - self.start_time
                    achievements_manager.check_time_achievements(elapsed_time, self.mode)
                    self.game.game_over(elapsed_time)
                    self.state = GameState.GAME_OVER
                    
            elif self.mode == 'speedrun':
                if self.game.score >= self.speedrun_target:
                    elapsed_time = time.time() - self.start_time
                    achievements_manager.check_time_achievements(elapsed_time, self.mode)
                    self.game.game_over(elapsed_time)
                    self.state = GameState.GAME_OVER

def main():
    global WINDOW_WIDTH, WINDOW_HEIGHT, CELL_SIZE, CELL_NUMBER_X, CELL_NUMBER_Y
    
    try:
        print("Creating game window...")
        screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        pygame.display.set_caption('Snake Game - Controls: Arrow Keys or WASD')
        clock = pygame.time.Clock()
    except Exception as e:
        print(f"Error creating window: {e}")
        sys.exit(1)
    
    game_manager = GameManager()
    
    SCREEN_UPDATE = pygame.USEREVENT
    
    def update_game_speed():
        if game_manager.game:
            speed = game_manager.game.game_speed
            if game_manager.game.active_effects['speed_boost']['active']:
                speed = speed // 2
            pygame.time.set_timer(SCREEN_UPDATE, speed)
    
    def restart_with_new_settings():
        global WINDOW_WIDTH, WINDOW_HEIGHT, CELL_SIZE, CELL_NUMBER_X, CELL_NUMBER_Y
        WINDOW_WIDTH, WINDOW_HEIGHT, CELL_SIZE = settings.get_field_dimensions()
        CELL_NUMBER_X = WINDOW_WIDTH // CELL_SIZE
        CELL_NUMBER_Y = WINDOW_HEIGHT // CELL_SIZE
        
        # Recreate window with new dimensions
        nonlocal screen
        screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        
        # Recreate menu with new dimensions
        game_manager.main_menu = MainMenu()
        game_manager.settings_menu = SettingsMenu()
        game_manager.records_menu = RecordsMenu()
        game_manager.main_menu.update_language()
        game_manager.records_menu.update_language()
    
    running = True
    while running:
        mouse_pos = pygame.mouse.get_pos()
        mouse_click = False
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:  # Левая кнопка мыши
                    mouse_click = True
                    
            elif game_manager.state == GameState.PLAYING:
                if event.type == SCREEN_UPDATE:
                    game_manager.update()
                    update_game_speed()
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        game_manager.state = GameState.MAIN_MENU
                    elif event.key == pygame.K_UP or event.key == pygame.K_w:
                        if game_manager.game.snake.direction.y != 1:
                            game_manager.game.snake.direction = Vector2(0, -1)
                    elif event.key == pygame.K_DOWN or event.key == pygame.K_s:
                        if game_manager.game.snake.direction.y != -1:
                            game_manager.game.snake.direction = Vector2(0, 1)
                    elif event.key == pygame.K_RIGHT or event.key == pygame.K_d:
                        if game_manager.game.snake.direction.x != -1:
                            game_manager.game.snake.direction = Vector2(1, 0)
                    elif event.key == pygame.K_LEFT or event.key == pygame.K_a:
                        if game_manager.game.snake.direction.x != 1:
                            game_manager.game.snake.direction = Vector2(-1, 0)
                            
            elif game_manager.state == GameState.GAME_OVER:
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_SPACE:
                        game_manager.reset_game(game_manager.mode)
                        game_manager.state = GameState.PLAYING
                        update_game_speed()
                    elif event.key == pygame.K_ESCAPE:
                        game_manager.state = GameState.MAIN_MENU
        
        # Обработка состояний
        if game_manager.state == GameState.MAIN_MENU:
            game_manager.main_menu.update(mouse_pos)
            game_manager.main_menu.draw(screen)
            
            if mouse_click:
                selected_mode = game_manager.main_menu.handle_click(mouse_pos, mouse_click)
                if selected_mode:
                    if selected_mode in ['classic', 'time_attack', 'challenge', 'speedrun', 'maze']:
                        game_manager.reset_game(selected_mode)
                        game_manager.state = GameState.PLAYING
                        update_game_speed()
                    elif selected_mode == 'settings':
                        game_manager.state = GameState.SETTINGS
                    elif selected_mode == 'records':
                        game_manager.state = GameState.RECORDS
                    elif selected_mode == 'achievements':
                        game_manager.state = GameState.ACHIEVEMENTS
                    elif selected_mode == 'exit':
                        running = False
                        
        elif game_manager.state == GameState.PLAYING:
            screen.fill(BLACK)
            game_manager.game.draw_elements(screen)
            
            # Update and draw achievement notifications
            achievements_manager.update_notifications()
            achievements_manager.draw_notifications(screen)
            
            # Дополнительная информация для разных режимов
            if game_manager.mode == 'time_attack':
                elapsed_time = time.time() - game_manager.start_time
                remaining_time = max(0, game_manager.time_limit - elapsed_time)
                font = pygame.font.Font(None, 36)
                time_text = font.render(f'{localization.get_text("time")}: {int(remaining_time)}{localization.get_text("seconds")}', True, WHITE)
                screen.blit(time_text, (WINDOW_WIDTH - 150, 30))
                
            elif game_manager.mode == 'challenge':
                y_offset = 70
                font = pygame.font.Font(None, 24)
                for task in game_manager.challenge_tasks:
                    color = GREEN if task['completed'] else WHITE
                    task_text = font.render(f"{'✓' if task['completed'] else '○'} {task['description']}: {task['current']}/{task['target']}", True, color)
                    screen.blit(task_text, (10, y_offset))
                    y_offset += 25
                    
            elif game_manager.mode == 'speedrun':
                elapsed_time = time.time() - game_manager.start_time
                font = pygame.font.Font(None, 36)
                time_text = font.render(f'{localization.get_text("time")}: {elapsed_time:.1f}{localization.get_text("seconds")}', True, WHITE)
                target_text = font.render(f'{localization.get_text("target")}: {game_manager.speedrun_target}', True, WHITE)
                screen.blit(time_text, (WINDOW_WIDTH - 150, 30))
                screen.blit(target_text, (WINDOW_WIDTH - 150, 60))
                
            if game_manager.game.check_fail():
                elapsed_time = time.time() - game_manager.start_time
                game_manager.game.game_over(elapsed_time)
                game_manager.state = GameState.GAME_OVER
                
        elif game_manager.state == GameState.GAME_OVER:
            game_manager.game.game_over()
            
        elif game_manager.state == GameState.SETTINGS:
            game_manager.settings_menu.update(mouse_pos)
            game_manager.settings_menu.draw(screen)
            
            if mouse_click:
                action = game_manager.settings_menu.handle_click(mouse_pos, mouse_click)
                if action == 'apply':
                    needs_restart = game_manager.settings_menu.apply_settings()
                    if needs_restart:
                        restart_with_new_settings()
                    else:
                        # Update main menu and records menu language
                        game_manager.main_menu.update_language()
                        game_manager.records_menu.update_language()
                    game_manager.state = GameState.MAIN_MENU
                elif action == 'back':
                    game_manager.settings_menu.cancel_changes()
                    game_manager.state = GameState.MAIN_MENU
            
            keys = pygame.key.get_pressed()
            if keys[pygame.K_ESCAPE]:
                game_manager.settings_menu.cancel_changes()
                game_manager.state = GameState.MAIN_MENU
                
        elif game_manager.state == GameState.RECORDS:
            game_manager.records_menu.update(mouse_pos)
            game_manager.records_menu.draw(screen)
            
            if mouse_click:
                action = game_manager.records_menu.handle_click(mouse_pos, mouse_click)
                if action == 'back':
                    game_manager.state = GameState.MAIN_MENU
            
            keys = pygame.key.get_pressed()
            if keys[pygame.K_ESCAPE]:
                game_manager.state = GameState.MAIN_MENU
                
        elif game_manager.state == GameState.ACHIEVEMENTS:
            screen.fill(BLACK)
            
            # Simple achievements display (can be enhanced later)
            title_font = pygame.font.Font(None, 72)
            title_text = title_font.render(localization.get_text('achievements'), True, WHITE)
            title_rect = title_text.get_rect(center=(WINDOW_WIDTH // 2, 80))
            screen.blit(title_text, title_rect)
            
            # Display achievements in a grid
            achievement_font = pygame.font.Font(None, 32)
            desc_font = pygame.font.Font(None, 24)
            
            achievements_list = list(achievements_manager.achievements_data.keys())
            cols = 3
            rows = (len(achievements_list) + cols - 1) // cols
            
            start_x = 100
            start_y = 150
            cell_width = (WINDOW_WIDTH - 200) // cols
            cell_height = 120
            
            for i, achievement_id in enumerate(achievements_list):
                row = i // cols
                col = i % cols
                
                x = start_x + col * cell_width
                y = start_y + row * cell_height
                
                # Check if unlocked
                is_unlocked = achievement_id in achievements_manager.user_achievements['unlocked']
                
                # Draw background
                color = (50, 100, 50) if is_unlocked else (50, 50, 50)
                pygame.draw.rect(screen, color, (x, y, cell_width - 10, cell_height - 10))
                pygame.draw.rect(screen, WHITE, (x, y, cell_width - 10, cell_height - 10), 2)
                
                # Draw icon
                icon = achievements_manager.achievements_data[achievement_id]['icon']
                icon_text = achievement_font.render(icon, True, WHITE)
                screen.blit(icon_text, (x + 10, y + 10))
                
                # Draw title
                title = localization.get_text(achievement_id)
                if len(title) > 15:
                    title = title[:15] + "..."
                title_text = achievement_font.render(title, True, WHITE if is_unlocked else (128, 128, 128))
                screen.blit(title_text, (x + 50, y + 10))
                
                # Draw description
                desc = localization.get_text(f"{achievement_id}_desc")
                if len(desc) > 30:
                    desc = desc[:30] + "..."
                desc_text = desc_font.render(desc, True, (200, 200, 200) if is_unlocked else (100, 100, 100))
                screen.blit(desc_text, (x + 10, y + 45))
                
                # Draw status
                status = localization.get_text('unlocked') if is_unlocked else localization.get_text('locked')
                status_color = (255, 215, 0) if is_unlocked else (128, 128, 128)
                status_text = desc_font.render(status, True, status_color)
                screen.blit(status_text, (x + 10, y + 75))
            
            # Back instruction
            back_font = pygame.font.Font(None, 36)
            back_text = back_font.render(localization.get_text('press_esc_return'), True, WHITE)
            back_rect = back_text.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT - 50))
            screen.blit(back_text, back_rect)
            
            keys = pygame.key.get_pressed()
            if keys[pygame.K_ESCAPE]:
                game_manager.state = GameState.MAIN_MENU
        
        pygame.display.update()
        clock.tick(60)
    
    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
