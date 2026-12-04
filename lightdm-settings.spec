Summary:	A configuration tool for the LightDM display manager
Summary(pl.UTF-8):	Narzędzie konfiguracyjne dla zarządcy sesji graficznych LightDM
Name:		lightdm-settings
Version:	2.1.3
Release:	2
License:	GPL v3
Group:		X11/Applications
#Source0Download: https://github.com/linuxmint/lightdm-settings/tags
Source0:	https://github.com/linuxmint/lightdm-settings/archive/%{version}/%{name}-%{version}.tar.gz
# Source0-md5:	56e18df6731889f8bac8aa7eb31d5e6d
URL:		https://github.com/linuxmint/lightdm-settings
BuildRequires:	gettext-tools
# GdkPixbuf typemap
Requires:	gdk-pixbuf2
# GLib typemap
Requires:	glib2 >= 2.0
# Gtk-3.0 typemap
Requires:	gtk+3 >= 3.0
Requires:	python3-pygobject3 >= 3.0
BuildArch:	noarch
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
A configuration tool for the LightDM display manager.

This tool currently lets users configure slick-greeter.

%description -l pl.UTF-8
Narzędzie konfiguracyjne dla zarządcy sesji graficznych LightDM.

Obecnie pozwala użytkownikom konfigurować slick-greeter.

%prep
%setup -q

%build
%{__make}

%install
rm -rf $RPM_BUILD_ROOT
install -d $RPM_BUILD_ROOT

cp -pr usr $RPM_BUILD_ROOT

# not supported by glibc (as of 2.44)
%{__rm} -r $RPM_BUILD_ROOT%{_localedir}/{ie,nap,sn}

%find_lang %{name}

%clean
rm -rf $RPM_BUILD_ROOT

%files -f %{name}.lang
%defattr(644,root,root,755)
%doc README.md
%attr(755,root,root) %{_bindir}/lightdm-settings
%dir %{_prefix}/lib/lightdm-settings
%attr(755,root,root) %{_prefix}/lib/lightdm-settings/lightdm-settings
%{_prefix}/lib/lightdm-settings/*.py
%{_datadir}/polkit-1/actions/org.x.lightdm-settings.policy
%{_desktopdir}/lightdm-settings.desktop
%{_iconsdir}/hicolor/*x*/apps/lightdm-settings.png
%{_iconsdir}/hicolor/scalable/apps/lightdm-settings.svg
