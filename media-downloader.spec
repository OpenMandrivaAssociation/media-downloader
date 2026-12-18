Summary:	A Qt/C++ front end to yt-dlp, youtube-dl and many more
Name:	media-downloader
Version:	5.6.9
Release:	1
License:	GPL-2.0-or-later
Group:	Video
Url:	https://github.com/mhogomchungu/media-downloader
Source0:	https://github.com/mhogomchungu/media-downloader/archive/refs/tags/%{version}/%{name}-%{version}.tar.gz
BuildSystem:	cmake
BuildOption:	-DBUILD_WITH_QT6=ON
BuildRequires:	cmake
BuildRequires:	desktop-file-utils
BuildRequires:	make
BuildRequires:	cmake(Qt6Core)
BuildRequires:	cmake(Qt6Gui)
BuildRequires:	cmake(Qt6Network)
BuildRequires:	cmake(Qt6Widgets)
BuildRequires:	pkgconfig(gl)
BuildRequires:	pkgconfig(vulkan)
Requires:		yt-dlp
Requires:		aria2

%description
This project is a Qt/C++ based GUI front-end to multiple CLI based tools that
deal with downloading online media.
Yt-dlp CLI tool is the default supported tool and other tools can be added by
downloading their extension.
A list of supported extensions is managed in the Wiki for the project.
Features offered:-
 1. The GUI can be used to download any media from any website supported by
    installed extensions.
 2. The GUI offers a configurable list of preset options that can be used to
     download media if they are provided in multiple formats.
 3. The GUI offers an ability to do unlimited number of parallel downloads. Be
    careful with this ability because doing too many parallel downloads may
    cause the host to ban you.
 4. The GUI offers an ability to do batch downloads by entering individual
    link in the UI or telling the app to read them from a local file.
 5. The GUI offers an ability to download playlist from websites that supports
    them like youtube.
 6. The GUI offers ability to manage links to playlist to easily monitor their
    activities(subscriptions).
 7. The GUI is offered in multiple languages and as of this writing, the
    supported languages are English, Chinese, Spanish, Polish, Turkish,
    Russian, Japanese, French and Italian.

%files -f %{name}.lang
%doc changelog README.md
%license LICENSE
%{_bindir}/%{name}
%dir %{_datadir}/%{name}/
%dir %{_datadir}/%{name}/translations/
%{_datadir}/applications/%{name}.desktop
%{_datadir}/pixmaps/%{name}.png

#-----------------------------------------------------------------------------

%install -a

%find_lang %{name} --all-name --with-qt
