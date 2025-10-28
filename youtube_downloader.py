#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import sys
import json
import subprocess
import re
import shutil
from pathlib import Path
from typing import Dict, List, Optional, Tuple
from dataclasses import dataclass
from enum import Enum
from datetime import datetime
from colorama import init, Fore, Style

init(autoreset=True)


TRANSLATIONS = {
    'en': {
        'header': 'YOUTUBE DOWNLOADER',
        'main_menu': 'MAIN MENU',
        'current_folder': 'Current folder',
        'download_video': 'Download a video',
        'download_audio': 'Download audio only',
        'show_info': 'Show detailed video information',
        'configure_dest': 'Configure destination folder',
        'open_folder': 'Open downloads folder',
        'quit': 'Quit',
        'your_choice': 'Your choice',
        'youtube_url': 'YOUTUBE URL',
        'enter_url': 'Enter YouTube video URL',
        'invalid_url': 'Invalid YouTube URL',
        'video_quality': 'VIDEO QUALITY',
        'choose_quality': 'Choose quality',
        'video_format': 'VIDEO FORMAT',
        'choose_format': 'Choose format',
        'audio_quality': 'AUDIO QUALITY',
        'audio_format': 'AUDIO FORMAT',
        'recommended': 'recommended',
        'lossless': 'lossless',
        'downloading': 'Downloading...',
        'download_failed': 'Download failed',
        'download_success': 'Download completed successfully',
        'location': 'Location',
        'quality': 'Quality',
        'format': 'Format',
        'retrieving_info': 'Retrieving detailed information...',
        'cannot_retrieve': 'Cannot retrieve information',
        'general_info': 'GENERAL INFORMATION',
        'title': 'Title',
        'video_id': 'Video ID',
        'url': 'URL',
        'description': 'Description',
        'author_channel': 'AUTHOR / CHANNEL',
        'channel_name': 'Channel name',
        'channel_id': 'Channel ID',
        'channel_url': 'Channel URL',
        'subscribers': 'Subscribers',
        'statistics': 'STATISTICS',
        'views': 'Views',
        'likes': 'Likes',
        'comments': 'Comments',
        'average_rating': 'Average rating',
        'technical_details': 'TECHNICAL DETAILS',
        'duration': 'Duration',
        'upload_date': 'Upload date',
        'resolution': 'Resolution',
        'fps': 'FPS',
        'video_codec': 'Video codec',
        'audio_codec': 'Audio codec',
        'estimated_size': 'Estimated size',
        'other_info': 'OTHER INFORMATION',
        'categories': 'Categories',
        'tags': 'Tags',
        'language': 'Language',
        'age_limit': 'Age limit',
        'all_ages': 'All ages',
        'availability': 'Availability',
        'public': 'Public',
        'available_formats': 'AVAILABLE FORMATS',
        'total_formats': 'Total formats',
        'video_formats': 'Video formats',
        'audio_formats': 'Audio formats',
        'top_video_quality': 'Top 5 video qualities available',
        'top_audio_quality': 'Top 5 audio qualities available',
        'thumbnails': 'THUMBNAILS',
        'thumbnail_count': 'Number of thumbnails',
        'best_resolution': 'Best resolution',
        'subtitles': 'SUBTITLES',
        'available_languages': 'Available languages',
        'dest_config': 'DESTINATION FOLDER CONFIGURATION',
        'current_dest': 'Current folder',
        'system_downloads': 'System Downloads folder',
        'desktop': 'Desktop',
        'program_folder': 'Program folder',
        'custom_folder': 'Custom folder (choose location)',
        'cancel': 'Cancel',
        'choose_dest': 'Choose destination',
        'enter_path': 'Enter full folder path',
        'dest_updated': 'Destination folder updated',
        'cannot_set_folder': 'Cannot set this folder. Check the path.',
        'empty_input': 'Empty input. Please try again.',
        'invalid_option': 'Invalid option. Choose from',
        'ytdlp_not_installed': 'yt-dlp is not installed or not found',
        'run_via_batch': 'Please run the program via start.bat',
        'press_enter': 'Press Enter to continue...',
        'program_ended': 'Program ended. Goodbye.',
        'interrupted': 'Program interrupted by user.',
        'unexpected_error': 'Unexpected error',
        'cannot_open_folder': 'Cannot open folder',
        'best_available': 'Best quality available',
        'and_more': 'and {count} more tags',
        'ffmpeg_missing': 'FFmpeg is not installed on this system.',
        'ffmpeg_install': 'Install FFmpeg to unlock full quality downloads and audio extraction.',
        'ffmpeg_progressive': 'Falling back to single stream download without merging.',
        'ffmpeg_audio_block': 'Audio extraction requires FFmpeg. Please install it before continuing.',
    },
    'fr': {
        'header': 'TELECHARGEUR YOUTUBE',
        'main_menu': 'MENU PRINCIPAL',
        'current_folder': 'Dossier actuel',
        'download_video': 'Telecharger une video',
        'download_audio': 'Telecharger audio uniquement',
        'show_info': 'Afficher les informations detaillees',
        'configure_dest': 'Configurer le dossier de destination',
        'open_folder': 'Ouvrir le dossier de telechargements',
        'quit': 'Quitter',
        'your_choice': 'Votre choix',
        'youtube_url': 'URL YOUTUBE',
        'enter_url': 'Entrez l\'URL de la video YouTube',
        'invalid_url': 'URL YouTube invalide',
        'video_quality': 'QUALITE VIDEO',
        'choose_quality': 'Choisissez la qualite',
        'video_format': 'FORMAT VIDEO',
        'choose_format': 'Choisissez le format',
        'audio_quality': 'QUALITE AUDIO',
        'audio_format': 'FORMAT AUDIO',
        'recommended': 'recommande',
        'lossless': 'sans perte',
        'downloading': 'Telechargement en cours...',
        'download_failed': 'Echec du telechargement',
        'download_success': 'Telechargement termine avec succes',
        'location': 'Localisation',
        'quality': 'Qualite',
        'format': 'Format',
        'retrieving_info': 'Recuperation des informations detaillees...',
        'cannot_retrieve': 'Impossible de recuperer les informations',
        'general_info': 'INFORMATIONS GENERALES',
        'title': 'Titre',
        'video_id': 'ID Video',
        'url': 'URL',
        'description': 'Description',
        'author_channel': 'AUTEUR / CHAINE',
        'channel_name': 'Nom de la chaine',
        'channel_id': 'ID de la chaine',
        'channel_url': 'URL de la chaine',
        'subscribers': 'Abonnes',
        'statistics': 'STATISTIQUES',
        'views': 'Vues',
        'likes': 'Likes',
        'comments': 'Commentaires',
        'average_rating': 'Note moyenne',
        'technical_details': 'DETAILS TECHNIQUES',
        'duration': 'Duree',
        'upload_date': 'Date de publication',
        'resolution': 'Resolution',
        'fps': 'FPS',
        'video_codec': 'Codec video',
        'audio_codec': 'Codec audio',
        'estimated_size': 'Taille estimee',
        'other_info': 'AUTRES INFORMATIONS',
        'categories': 'Categories',
        'tags': 'Tags',
        'language': 'Langue',
        'age_limit': 'Age limite',
        'all_ages': 'Tout public',
        'availability': 'Disponibilite',
        'public': 'Public',
        'available_formats': 'FORMATS DISPONIBLES',
        'total_formats': 'Nombre total de formats',
        'video_formats': 'Formats video',
        'audio_formats': 'Formats audio',
        'top_video_quality': 'Top 5 qualites video disponibles',
        'top_audio_quality': 'Top 5 qualites audio disponibles',
        'thumbnails': 'MINIATURES',
        'thumbnail_count': 'Nombre de miniatures',
        'best_resolution': 'Meilleure resolution',
        'subtitles': 'SOUS-TITRES',
        'available_languages': 'Langues disponibles',
        'dest_config': 'CONFIGURATION DU DOSSIER DE DESTINATION',
        'current_dest': 'Dossier actuel',
        'system_downloads': 'Dossier Telechargements systeme',
        'desktop': 'Bureau',
        'program_folder': 'Dossier du programme',
        'custom_folder': 'Dossier personnalise (choisir un emplacement)',
        'cancel': 'Annuler',
        'choose_dest': 'Choisissez la destination',
        'enter_path': 'Entrez le chemin complet du dossier',
        'dest_updated': 'Dossier de destination mis a jour',
        'cannot_set_folder': 'Impossible de definir ce dossier. Verifiez le chemin.',
        'empty_input': 'Entree vide. Veuillez reessayer.',
        'invalid_option': 'Option invalide. Choisissez parmi',
        'ytdlp_not_installed': 'yt-dlp n\'est pas installe ou introuvable',
        'run_via_batch': 'Veuillez lancer le programme via start.bat',
        'press_enter': 'Appuyez sur Entree pour continuer...',
        'program_ended': 'Programme termine. Au revoir.',
        'interrupted': 'Programme interrompu par l\'utilisateur.',
        'unexpected_error': 'Erreur inattendue',
        'cannot_open_folder': 'Impossible d\'ouvrir le dossier',
        'best_available': 'Meilleure qualite disponible',
        'and_more': 'et {count} autres tags',
        'ffmpeg_missing': 'FFmpeg n\'est pas installe sur ce systeme.',
        'ffmpeg_install': 'Installez FFmpeg pour debloquer les meilleures qualites et l\'extraction audio.',
        'ffmpeg_progressive': 'Passage en telechargement flux unique sans fusion.',
        'ffmpeg_audio_block': 'L\'extraction audio necessite FFmpeg. Installez-le avant de continuer.',
    }
}


class MediaType(Enum):
    VIDEO = "video"
    AUDIO = "audio"


class VideoQuality(Enum):
    SD_480 = ("480p", "bestvideo[height<=480]+bestaudio/best[height<=480]", "best[height<=480]")
    HD_720 = ("720p", "bestvideo[height<=720]+bestaudio/best[height<=720]", "best[height<=720]")
    FULL_HD_1080 = ("1080p", "bestvideo[height<=1080]+bestaudio/best[height<=1080]", "best[height<=1080]")
    QHD_1440 = ("1440p", "bestvideo[height<=1440]+bestaudio/best[height<=1440]", "best[height<=1440]")
    UHD_4K = ("4K", "bestvideo[height<=2160]+bestaudio/best[height<=2160]", "best[height<=2160]")
    BEST = ("best_available", "bestvideo+bestaudio/best", "best")


class AudioQuality(Enum):
    LOW = ("128 kbps", "128")
    STANDARD = ("192 kbps", "192")
    HIGH = ("256 kbps", "256")
    VERY_HIGH = ("320 kbps", "320")


class VideoFormat(Enum):
    MP4 = "mp4"
    MKV = "mkv"
    WEBM = "webm"
    AVI = "avi"


class AudioFormat(Enum):
    MP3 = "mp3"
    M4A = "m4a"
    OPUS = "opus"
    FLAC = "flac"
    WAV = "wav"


@dataclass
class DownloadConfig:
    url: str
    media_type: MediaType
    output_path: Path
    quality: str
    format: str
    additional_args: Optional[List[str]] = None


class DestinationType(Enum):
    DOWNLOADS = "downloads"
    DESKTOP = "desktop"
    PROGRAM_FOLDER = "program"
    CUSTOM = "custom"


class Translator:
    def __init__(self, language: str = 'en'):
        self.language = language
    
    def t(self, key: str) -> str:
        return TRANSLATIONS.get(self.language, TRANSLATIONS['en']).get(key, key)
    
    def set_language(self, language: str) -> None:
        if language in TRANSLATIONS:
            self.language = language


class UIManager:
    
    SEPARATOR_LENGTH = 80
    
    def __init__(self, translator: Translator):
        self.t = translator
    
    @staticmethod
    def clear_screen() -> None:
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def print_header(self) -> None:
        header = f"""
{Fore.CYAN}{'═' * UIManager.SEPARATOR_LENGTH}
{Fore.WHITE}{self.t.t('header').center(UIManager.SEPARATOR_LENGTH)}
{Fore.CYAN}{'═' * UIManager.SEPARATOR_LENGTH}{Style.RESET_ALL}
"""
        print(header)
    
    @staticmethod
    def print_section_title(title: str) -> None:
        print(f"\n{Fore.YELLOW}{title}{Style.RESET_ALL}")
        print(f"{Fore.CYAN}{'─' * len(title)}{Style.RESET_ALL}\n")
    
    @staticmethod
    def print_menu(options: Dict[str, str]) -> None:
        for key, value in options.items():
            print(f"  {Fore.CYAN}[{key}]{Style.RESET_ALL} {value}")
        print()
    
    def get_input(self, prompt: str, valid_options: Optional[List[str]] = None) -> str:
        while True:
            user_input = input(f"{Fore.MAGENTA}> {prompt}: {Style.RESET_ALL}").strip()
            
            if valid_options is None:
                if user_input:
                    return user_input
                print(f"{Fore.RED}{self.t.t('empty_input')}{Style.RESET_ALL}")
                continue
            
            if user_input in valid_options:
                return user_input
            
            print(f"{Fore.RED}{self.t.t('invalid_option')}: {', '.join(valid_options)}{Style.RESET_ALL}")
    
    @staticmethod
    def print_success(message: str) -> None:
        print(f"\n{Fore.GREEN}[SUCCESS] {message}{Style.RESET_ALL}")
    
    @staticmethod
    def print_error(message: str) -> None:
        print(f"\n{Fore.RED}[ERROR] {message}{Style.RESET_ALL}")
    
    @staticmethod
    def print_info(message: str) -> None:
        print(f"{Fore.YELLOW}[INFO] {message}{Style.RESET_ALL}")
    
    @staticmethod
    def print_progress(message: str) -> None:
        print(f"\n{Fore.CYAN}{message}{Style.RESET_ALL}\n")
    
    def wait_for_user(self) -> None:
        input(f"\n{Fore.WHITE}{self.t.t('press_enter')}{Style.RESET_ALL}")


class URLValidator:
    
    YOUTUBE_PATTERNS = [
        r'(?:https?://)?(?:www\.)?youtube\.com/watch\?v=[\w-]+',
        r'(?:https?://)?(?:www\.)?youtu\.be/[\w-]+',
        r'(?:https?://)?(?:www\.)?youtube\.com/embed/[\w-]+',
        r'(?:https?://)?(?:www\.)?youtube\.com/v/[\w-]+'
    ]
    
    @classmethod
    def is_valid_youtube_url(cls, url: str) -> bool:
        if not url:
            return False
        return any(re.match(pattern, url) for pattern in cls.YOUTUBE_PATTERNS)
    
    @staticmethod
    def normalize_url(url: str) -> str:
        return url.strip()


class DownloadManager:
    
    def __init__(self, download_directory: Path, translator: Translator):
        self.download_directory = download_directory
        self.download_directory.mkdir(exist_ok=True, parents=True)
        self.config_file = Path.cwd() / "downloader_config.json"
        self.t = translator
        self.ffmpeg_available = self.detect_ffmpeg()
        self.ffmpeg_notice_shown = False
        self.load_config()
    
    def load_config(self) -> None:
        if self.config_file.exists():
            try:
                with open(self.config_file, 'r', encoding='utf-8') as f:
                    config = json.load(f)
                    saved_path = config.get('download_path')
                    saved_lang = config.get('language', 'en')
                    if saved_path and Path(saved_path).exists():
                        self.download_directory = Path(saved_path)
                    self.t.set_language(saved_lang)
            except Exception:
                pass
    
    def detect_ffmpeg(self) -> bool:
        return shutil.which('ffmpeg') is not None

    def save_config(self, language: Optional[str] = None) -> None:
        try:
            config = {
                'download_path': str(self.download_directory),
                'language': language if language else self.t.language
            }
            with open(self.config_file, 'w', encoding='utf-8') as f:
                json.dump(config, f, indent=2)
        except Exception:
            pass
    
    def get_downloads_folder(self) -> Path:
        return Path.home() / "Downloads"
    
    def get_desktop_folder(self) -> Path:
        return Path.home() / "Desktop"
    
    def get_program_folder(self) -> Path:
        return Path.cwd() / "Downloads"
    
    def set_download_directory(self, destination_type: DestinationType, custom_path: Optional[str] = None) -> bool:
        try:
            if destination_type == DestinationType.DOWNLOADS:
                self.download_directory = self.get_downloads_folder()
            elif destination_type == DestinationType.DESKTOP:
                self.download_directory = self.get_desktop_folder()
            elif destination_type == DestinationType.PROGRAM_FOLDER:
                self.download_directory = self.get_program_folder()
            elif destination_type == DestinationType.CUSTOM and custom_path:
                self.download_directory = Path(custom_path)
            
            self.download_directory.mkdir(exist_ok=True, parents=True)
            self.save_config()
            return True
        except Exception:
            return False
    
    def check_ytdlp_installed(self) -> bool:
        try:
            result = subprocess.run(
                ['yt-dlp', '--version'],
                capture_output=True,
                text=True,
                check=False
            )
            return result.returncode == 0
        except FileNotFoundError:
            return False
    
    def get_video_info(self, url: str) -> Optional[Dict]:
        try:
            cmd = [
                'yt-dlp',
                '--dump-json',
                '--no-playlist',
                '--skip-download',
                url
            ]
            result = subprocess.run(cmd, capture_output=True, text=True, check=True)
            return json.loads(result.stdout)
        except (subprocess.CalledProcessError, json.JSONDecodeError, FileNotFoundError):
            return None
    
    def build_download_command(self, config: DownloadConfig) -> List[str]:
        output_template = str(config.output_path / '%(title)s.%(ext)s')
        
        cmd = ['yt-dlp']
        
        if config.media_type == MediaType.VIDEO:
            cmd.extend(['-f', config.quality])
            if self.ffmpeg_available:
                cmd.extend(['--merge-output-format', config.format])
        else:
            cmd.extend([
                '-x',
                '--audio-format', config.format,
                '--audio-quality', config.quality
            ])
        
        cmd.extend(['-o', output_template])
        
        if config.additional_args:
            cmd.extend(config.additional_args)
        
        cmd.append(config.url)
        
        return cmd
    
    def download(self, config: DownloadConfig) -> bool:
        cmd = self.build_download_command(config)
        
        try:
            UIManager.print_progress(self.t.t('downloading'))
            result = subprocess.run(cmd, check=True)
            return result.returncode == 0
        except subprocess.CalledProcessError as e:
            UIManager.print_error(f"{self.t.t('download_failed')} (code: {e.returncode})")
            return False
        except FileNotFoundError:
            UIManager.print_error(self.t.t('ytdlp_not_installed'))
            UIManager.print_info(self.t.t('run_via_batch'))
            return False
    
    def open_download_folder(self) -> None:
        try:
            if os.name == 'nt':
                os.startfile(str(self.download_directory))
            elif sys.platform == 'darwin':
                subprocess.run(['open', str(self.download_directory)])
            else:
                subprocess.run(['xdg-open', str(self.download_directory)])
        except Exception as e:
            UIManager.print_error(f"{self.t.t('cannot_open_folder')}: {e}")


class Application:
    
    def __init__(self):
        self.translator = Translator()
        self.ui = UIManager(self.translator)
        self.download_manager = DownloadManager(Path.cwd() / "Downloads", self.translator)
        self.validator = URLValidator()
    
    def select_language(self) -> None:
        self.ui.clear_screen()
        print(f"\n{Fore.CYAN}{'═' * 80}")
        print(f"{Fore.WHITE}{'LANGUAGE SELECTION / SELECTION DE LANGUE'.center(80)}")
        print(f"{Fore.CYAN}{'═' * 80}{Style.RESET_ALL}\n")
        
        lang_options = {
            '1': 'English',
            '2': 'Français'
        }
        
        UIManager.print_menu(lang_options)
        choice = input(f"{Fore.MAGENTA}> Your choice / Votre choix: {Style.RESET_ALL}").strip()
        
        if choice == '2':
            self.translator.set_language('fr')
        else:
            self.translator.set_language('en')
        
        self.download_manager.save_config(self.translator.language)
    
    def show_main_menu(self) -> str:
        self.ui.clear_screen()
        self.ui.print_header()
        self.ui.print_info(f"{self.translator.t('current_folder')}: {self.download_manager.download_directory}")
        self.ui.print_section_title(self.translator.t('main_menu'))
        
        menu_options = {
            '1': self.translator.t('download_video'),
            '2': self.translator.t('download_audio'),
            '3': self.translator.t('show_info'),
            '4': self.translator.t('configure_dest'),
            '5': self.translator.t('open_folder'),
            '6': self.translator.t('quit')
        }
        
        self.ui.print_menu(menu_options)
        return self.ui.get_input(self.translator.t('your_choice'), list(menu_options.keys()))
    
    def get_url_from_user(self) -> Optional[str]:
        self.ui.print_section_title(self.translator.t('youtube_url'))
        url = self.ui.get_input(self.translator.t('enter_url'))
        
        if not self.validator.is_valid_youtube_url(url):
            self.ui.print_error(self.translator.t('invalid_url'))
            return None
        
        return self.validator.normalize_url(url)
    
    def select_video_quality(self) -> Tuple[str, str]:
        self.ui.print_section_title(self.translator.t('video_quality'))
        
        quality_options = {
            '1': VideoQuality.SD_480.value[0],
            '2': VideoQuality.HD_720.value[0],
            '3': VideoQuality.FULL_HD_1080.value[0],
            '4': VideoQuality.QHD_1440.value[0],
            '5': VideoQuality.UHD_4K.value[0],
            '6': self.translator.t('best_available')
        }
        
        self.ui.print_menu(quality_options)
        choice = self.ui.get_input(self.translator.t('choose_quality'), list(quality_options.keys()))
        
        quality_map = {
            '1': VideoQuality.SD_480,
            '2': VideoQuality.HD_720,
            '3': VideoQuality.FULL_HD_1080,
            '4': VideoQuality.QHD_1440,
            '5': VideoQuality.UHD_4K,
            '6': VideoQuality.BEST
        }
        
        selected_quality = quality_map[choice]
        if self.download_manager.ffmpeg_available:
            quality_value = selected_quality.value[1]
        else:
            if not self.download_manager.ffmpeg_notice_shown:
                self.ui.print_error(self.translator.t('ffmpeg_missing'))
                self.ui.print_info(self.translator.t('ffmpeg_install'))
                self.ui.print_info(self.translator.t('ffmpeg_progressive'))
                self.download_manager.ffmpeg_notice_shown = True
            quality_value = selected_quality.value[2]
        
        return quality_value, quality_options[choice]
    
    def select_video_format(self) -> str:
        self.ui.print_section_title(self.translator.t('video_format'))
        
        format_options = {
            '1': f'{VideoFormat.MP4.value.upper()} ({self.translator.t("recommended")})',
            '2': VideoFormat.MKV.value.upper(),
            '3': VideoFormat.WEBM.value.upper(),
            '4': VideoFormat.AVI.value.upper()
        }
        
        self.ui.print_menu(format_options)
        choice = self.ui.get_input(self.translator.t('choose_format'), list(format_options.keys()))
        
        format_map = {
            '1': VideoFormat.MP4.value,
            '2': VideoFormat.MKV.value,
            '3': VideoFormat.WEBM.value,
            '4': VideoFormat.AVI.value
        }
        
        return format_map[choice]
    
    def select_audio_quality(self) -> Tuple[str, str]:
        self.ui.print_section_title(self.translator.t('audio_quality'))
        
        quality_options = {
            '1': AudioQuality.LOW.value[0],
            '2': AudioQuality.STANDARD.value[0],
            '3': AudioQuality.HIGH.value[0],
            '4': AudioQuality.VERY_HIGH.value[0]
        }
        
        self.ui.print_menu(quality_options)
        choice = self.ui.get_input(self.translator.t('choose_quality'), list(quality_options.keys()))
        
        quality_map = {
            '1': AudioQuality.LOW.value[1],
            '2': AudioQuality.STANDARD.value[1],
            '3': AudioQuality.HIGH.value[1],
            '4': AudioQuality.VERY_HIGH.value[1]
        }
        
        return quality_map[choice], quality_options[choice]
    
    def select_audio_format(self) -> str:
        self.ui.print_section_title(self.translator.t('audio_format'))
        
        format_options = {
            '1': f'{AudioFormat.MP3.value.upper()} ({self.translator.t("recommended")})',
            '2': f'{AudioFormat.M4A.value.upper()} (AAC)',
            '3': AudioFormat.OPUS.value.upper(),
            '4': f'{AudioFormat.FLAC.value.upper()} ({self.translator.t("lossless")})',
            '5': AudioFormat.WAV.value.upper()
        }
        
        self.ui.print_menu(format_options)
        choice = self.ui.get_input(self.translator.t('choose_format'), list(format_options.keys()))
        
        format_map = {
            '1': AudioFormat.MP3.value,
            '2': AudioFormat.M4A.value,
            '3': AudioFormat.OPUS.value,
            '4': AudioFormat.FLAC.value,
            '5': AudioFormat.WAV.value
        }
        
        return format_map[choice]
    
    def configure_destination(self) -> None:
        self.ui.print_section_title(self.translator.t('dest_config'))
        
        print(f"  {Fore.YELLOW}{self.translator.t('current_dest')}:{Style.RESET_ALL} {self.download_manager.download_directory}\n")
        
        dest_options = {
            '1': f'{self.translator.t("system_downloads")} ({self.download_manager.get_downloads_folder()})',
            '2': f'{self.translator.t("desktop")} ({self.download_manager.get_desktop_folder()})',
            '3': f'{self.translator.t("program_folder")} ({self.download_manager.get_program_folder()})',
            '4': self.translator.t('custom_folder'),
            '5': self.translator.t('cancel')
        }
        
        self.ui.print_menu(dest_options)
        choice = self.ui.get_input(self.translator.t('choose_dest'), list(dest_options.keys()))
        
        if choice == '5':
            return
        
        success = False
        
        if choice == '1':
            success = self.download_manager.set_download_directory(DestinationType.DOWNLOADS)
        elif choice == '2':
            success = self.download_manager.set_download_directory(DestinationType.DESKTOP)
        elif choice == '3':
            success = self.download_manager.set_download_directory(DestinationType.PROGRAM_FOLDER)
        elif choice == '4':
            custom_path = self.ui.get_input(self.translator.t('enter_path'))
            if custom_path:
                success = self.download_manager.set_download_directory(DestinationType.CUSTOM, custom_path)
        
        if success:
            self.ui.print_success(f"{self.translator.t('dest_updated')}: {self.download_manager.download_directory}")
        else:
            self.ui.print_error(self.translator.t('cannot_set_folder'))
    
    def handle_video_download(self) -> None:
        url = self.get_url_from_user()
        if not url:
            return
        
        quality, quality_name = self.select_video_quality()
        format_type = self.select_video_format()
        
        self.ui.print_info(f"{self.translator.t('quality')}: {quality_name}")
        self.ui.print_info(f"{self.translator.t('format')}: {format_type.upper()}")
        
        config = DownloadConfig(
            url=url,
            media_type=MediaType.VIDEO,
            output_path=self.download_manager.download_directory,
            quality=quality,
            format=format_type
        )
        
        success = self.download_manager.download(config)
        
        if success:
            self.ui.print_success(self.translator.t('download_success'))
            self.ui.print_info(f"{self.translator.t('location')}: {self.download_manager.download_directory}")
        else:
            self.ui.print_error(self.translator.t('download_failed'))
    
    def handle_audio_download(self) -> None:
        url = self.get_url_from_user()
        if not url:
            return

        if not self.download_manager.ffmpeg_available:
            self.ui.print_error(self.translator.t('ffmpeg_missing'))
            self.ui.print_info(self.translator.t('ffmpeg_install'))
            self.ui.print_info(self.translator.t('ffmpeg_audio_block'))
            return
        
        quality, quality_name = self.select_audio_quality()
        format_type = self.select_audio_format()
        
        self.ui.print_info(f"{self.translator.t('quality')}: {quality_name}")
        self.ui.print_info(f"{self.translator.t('format')}: {format_type.upper()}")
        
        config = DownloadConfig(
            url=url,
            media_type=MediaType.AUDIO,
            output_path=self.download_manager.download_directory,
            quality=quality + 'K',
            format=format_type
        )
        
        success = self.download_manager.download(config)
        
        if success:
            self.ui.print_success(self.translator.t('download_success'))
            self.ui.print_info(f"{self.translator.t('location')}: {self.download_manager.download_directory}")
        else:
            self.ui.print_error(self.translator.t('download_failed'))
    
    def format_duration(self, seconds: int) -> str:
        if not seconds:
            return "N/A"
        hours = seconds // 3600
        minutes = (seconds % 3600) // 60
        secs = seconds % 60
        if hours > 0:
            return f"{hours}h {minutes}m {secs}s"
        elif minutes > 0:
            return f"{minutes}m {secs}s"
        else:
            return f"{secs}s"
    
    def format_filesize(self, bytes_size: Optional[int]) -> str:
        if not bytes_size:
            return "N/A"
        for unit in ['B', 'KB', 'MB', 'GB']:
            if bytes_size < 1024.0:
                return f"{bytes_size:.2f} {unit}"
            bytes_size /= 1024.0
        return f"{bytes_size:.2f} TB"
    
    def format_date(self, date_str: Optional[str]) -> str:
        if not date_str:
            return "N/A"
        try:
            date_obj = datetime.strptime(date_str, "%Y%m%d")
            return date_obj.strftime("%d/%m/%Y")
        except Exception:
            return date_str
    
    def handle_video_info(self) -> None:
        url = self.get_url_from_user()
        if not url:
            return
        
        self.ui.print_progress(self.translator.t('retrieving_info'))
        
        info = self.download_manager.get_video_info(url)
        
        if info:
            self.ui.print_section_title(self.translator.t('general_info'))
            print(f"  {Fore.CYAN}{self.translator.t('title')}:{Style.RESET_ALL} {info.get('title', 'N/A')}")
            print(f"  {Fore.CYAN}{self.translator.t('video_id')}:{Style.RESET_ALL} {info.get('id', 'N/A')}")
            print(f"  {Fore.CYAN}{self.translator.t('url')}:{Style.RESET_ALL} {info.get('webpage_url', 'N/A')}")
            print(f"  {Fore.CYAN}{self.translator.t('description')}:{Style.RESET_ALL}")
            description = info.get('description', 'N/A')
            if description and len(description) > 200:
                print(f"    {description[:200]}...")
            else:
                print(f"    {description}")
            
            self.ui.print_section_title(self.translator.t('author_channel'))
            print(f"  {Fore.CYAN}{self.translator.t('channel_name')}:{Style.RESET_ALL} {info.get('uploader', 'N/A')}")
            print(f"  {Fore.CYAN}{self.translator.t('channel_id')}:{Style.RESET_ALL} {info.get('channel_id', 'N/A')}")
            print(f"  {Fore.CYAN}{self.translator.t('channel_url')}:{Style.RESET_ALL} {info.get('channel_url', 'N/A')}")
            print(f"  {Fore.CYAN}{self.translator.t('subscribers')}:{Style.RESET_ALL} {info.get('channel_follower_count', 'N/A'):,}" if info.get('channel_follower_count') else f"  {Fore.CYAN}{self.translator.t('subscribers')}:{Style.RESET_ALL} N/A")
            
            self.ui.print_section_title(self.translator.t('statistics'))
            print(f"  {Fore.CYAN}{self.translator.t('views')}:{Style.RESET_ALL} {info.get('view_count', 0):,}")
            print(f"  {Fore.CYAN}{self.translator.t('likes')}:{Style.RESET_ALL} {info.get('like_count', 'N/A'):,}" if info.get('like_count') else f"  {Fore.CYAN}{self.translator.t('likes')}:{Style.RESET_ALL} N/A")
            print(f"  {Fore.CYAN}{self.translator.t('comments')}:{Style.RESET_ALL} {info.get('comment_count', 'N/A'):,}" if info.get('comment_count') else f"  {Fore.CYAN}{self.translator.t('comments')}:{Style.RESET_ALL} N/A")
            print(f"  {Fore.CYAN}{self.translator.t('average_rating')}:{Style.RESET_ALL} {info.get('average_rating', 'N/A')}")
            
            self.ui.print_section_title(self.translator.t('technical_details'))
            print(f"  {Fore.CYAN}{self.translator.t('duration')}:{Style.RESET_ALL} {self.format_duration(info.get('duration', 0))}")
            print(f"  {Fore.CYAN}{self.translator.t('upload_date')}:{Style.RESET_ALL} {self.format_date(info.get('upload_date'))}")
            print(f"  {Fore.CYAN}{self.translator.t('resolution')}:{Style.RESET_ALL} {info.get('resolution', 'N/A')}")
            print(f"  {Fore.CYAN}{self.translator.t('fps')}:{Style.RESET_ALL} {info.get('fps', 'N/A')}")
            print(f"  {Fore.CYAN}{self.translator.t('video_codec')}:{Style.RESET_ALL} {info.get('vcodec', 'N/A')}")
            print(f"  {Fore.CYAN}{self.translator.t('audio_codec')}:{Style.RESET_ALL} {info.get('acodec', 'N/A')}")
            print(f"  {Fore.CYAN}{self.translator.t('estimated_size')}:{Style.RESET_ALL} {self.format_filesize(info.get('filesize'))}")
            
            self.ui.print_section_title(self.translator.t('other_info'))
            print(f"  {Fore.CYAN}{self.translator.t('categories')}:{Style.RESET_ALL} {', '.join(info.get('categories', [])) if info.get('categories') else 'N/A'}")
            print(f"  {Fore.CYAN}{self.translator.t('tags')}:{Style.RESET_ALL}")
            tags = info.get('tags', [])
            if tags:
                for i, tag in enumerate(tags[:10], 1):
                    print(f"    {i}. {tag}")
                if len(tags) > 10:
                    print(f"    ... {self.translator.t('and_more').format(count=len(tags) - 10)}")
            else:
                print("    N/A")
            
            print(f"  {Fore.CYAN}{self.translator.t('language')}:{Style.RESET_ALL} {info.get('language', 'N/A')}")
            print(f"  {Fore.CYAN}{self.translator.t('age_limit')}:{Style.RESET_ALL} {info.get('age_limit', self.translator.t('all_ages'))}")
            print(f"  {Fore.CYAN}{self.translator.t('availability')}:{Style.RESET_ALL} {info.get('availability', self.translator.t('public'))}")
            
            if 'formats' in info and info['formats']:
                self.ui.print_section_title(self.translator.t('available_formats'))
                print(f"  {Fore.CYAN}{self.translator.t('total_formats')}:{Style.RESET_ALL} {len(info['formats'])}")
                
                video_formats = [f for f in info['formats'] if f.get('vcodec') != 'none']
                audio_formats = [f for f in info['formats'] if f.get('acodec') != 'none' and f.get('vcodec') == 'none']
                
                print(f"  {Fore.CYAN}{self.translator.t('video_formats')}:{Style.RESET_ALL} {len(video_formats)}")
                print(f"  {Fore.CYAN}{self.translator.t('audio_formats')}:{Style.RESET_ALL} {len(audio_formats)}")
                
                print(f"\n  {Fore.YELLOW}{self.translator.t('top_video_quality')}:{Style.RESET_ALL}")
                video_formats_sorted = sorted(
                    [f for f in video_formats if f.get('height')],
                    key=lambda x: x.get('height', 0),
                    reverse=True
                )[:5]
                
                for fmt in video_formats_sorted:
                    height = fmt.get('height', 'N/A')
                    fps = fmt.get('fps', 'N/A')
                    ext = fmt.get('ext', 'N/A')
                    filesize = self.format_filesize(fmt.get('filesize'))
                    vcodec = fmt.get('vcodec', 'N/A')
                    print(f"    - {height}p @ {fps}fps | {ext.upper()} | {filesize} | Codec: {vcodec}")
                
                print(f"\n  {Fore.YELLOW}{self.translator.t('top_audio_quality')}:{Style.RESET_ALL}")
                audio_formats_sorted = sorted(
                    [f for f in audio_formats if f.get('abr')],
                    key=lambda x: x.get('abr', 0),
                    reverse=True
                )[:5]
                
                for fmt in audio_formats_sorted:
                    abr = fmt.get('abr', 'N/A')
                    asr = fmt.get('asr', 'N/A')
                    ext = fmt.get('ext', 'N/A')
                    filesize = self.format_filesize(fmt.get('filesize'))
                    acodec = fmt.get('acodec', 'N/A')
                    print(f"    - {abr} kbps @ {asr} Hz | {ext.upper()} | {filesize} | Codec: {acodec}")
            
            if info.get('thumbnails'):
                self.ui.print_section_title(self.translator.t('thumbnails'))
                thumbnails = info.get('thumbnails', [])
                print(f"  {Fore.CYAN}{self.translator.t('thumbnail_count')}:{Style.RESET_ALL} {len(thumbnails)}")
                if thumbnails:
                    best_thumb = max(thumbnails, key=lambda x: x.get('width', 0) * x.get('height', 0))
                    print(f"  {Fore.CYAN}{self.translator.t('best_resolution')}:{Style.RESET_ALL} {best_thumb.get('width')}x{best_thumb.get('height')}")
                    print(f"  {Fore.CYAN}{self.translator.t('url')}:{Style.RESET_ALL} {best_thumb.get('url', 'N/A')}")
            
            if info.get('subtitles'):
                self.ui.print_section_title(self.translator.t('subtitles'))
                subtitles = info.get('subtitles', {})
                print(f"  {Fore.CYAN}{self.translator.t('available_languages')}:{Style.RESET_ALL} {', '.join(subtitles.keys())}")
        else:
            self.ui.print_error(self.translator.t('cannot_retrieve'))
    
    def run(self) -> None:
        config_exists = (Path.cwd() / "downloader_config.json").exists()
        if not config_exists:
            self.select_language()
        
        if not self.download_manager.check_ytdlp_installed():
            self.ui.clear_screen()
            self.ui.print_header()
            self.ui.print_error(self.translator.t('ytdlp_not_installed'))
            self.ui.print_info(self.translator.t('run_via_batch'))
            self.ui.wait_for_user()
            return
        
        while True:
            try:
                choice = self.show_main_menu()
                
                if choice == '6':
                    self.ui.clear_screen()
                    print(f"\n{Fore.CYAN}{self.translator.t('program_ended')}{Style.RESET_ALL}\n")
                    sys.exit(0)
                
                elif choice == '5':
                    self.download_manager.open_download_folder()
                    self.ui.wait_for_user()
                
                elif choice == '1':
                    self.handle_video_download()
                    self.ui.wait_for_user()
                
                elif choice == '2':
                    self.handle_audio_download()
                    self.ui.wait_for_user()
                
                elif choice == '3':
                    self.handle_video_info()
                    self.ui.wait_for_user()
                
                elif choice == '4':
                    self.configure_destination()
                    self.ui.wait_for_user()
                
            except KeyboardInterrupt:
                print(f"\n\n{Fore.YELLOW}{self.translator.t('interrupted')}{Style.RESET_ALL}\n")
                sys.exit(0)
            except Exception as e:
                self.ui.print_error(f"{self.translator.t('unexpected_error')}: {str(e)}")
                self.ui.wait_for_user()


def main():
    app = Application()
    app.run()


if __name__ == "__main__":
    main()
