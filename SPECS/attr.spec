%bcond_with 32bit

Name:           attr
Version:        2.5.2
Release:        1%{?dist}

Summary:        Utilities for managing extended file attributes
Summary(ru):    Утилиты для управления расширенными атрибутами файлов

License:        GPL-2.0-or-later
URL:            https://savannah.nongnu.org/projects/attr
Source0:        https://download.savannah.gnu.org/releases/attr/%{name}-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

Provides:       libattr = %{version}-%{release}

%description
The attr package provides utilities and a library for managing extended
attributes on filesystems that support this feature. Extended attributes allow
storing additional metadata on files and are commonly used for access control
and security labeling.

%description -l ru
Пакет attr предоставляет утилиты и библиотеку для управления расширенными
атрибутами файлов в файловых системах, поддерживающих эту возможность.
Расширенные атрибуты позволяют хранить дополнительную метаинформацию и часто
используются для управления доступом и меток безопасности.

%package devel
Summary:        Development files for the attr library
Summary(ru):    Файлы для разработки для библиотеки attr
Requires:       %{name} = %{version}-%{release}
Provides:       libattr-devel = %{version}-%{release}

%description -n %{name}-devel
This package contains headers, pkg-config metadata, and development symlinks for
building software that uses libattr.

%description -l ru -n %{name}-devel
Пакет содержит заголовочные файлы, данные pkg-config и ссылки для разработки,
необходимые для сборки ПО, использующего libattr.

%if %{with 32bit}
%package_32bit
%endif

%prep
%autosetup -p1

%build
mkdir -p build64
pushd build64
%configure64 \
    --prefix=/usr \
    --disable-static \
    --sysconfdir=/etc \
    --docdir=%{_docdir}/%{name}-%{version}
%make_build
popd

%if %{with 32bit}
mkdir -pv build32
pushd build32
CC="gcc -m32" ../configure \
    --prefix=/usr \
    --disable-static \
    --sysconfdir=/etc \
    --libdir=/usr/lib32 \
    --host=i686-pc-linux-gnu
%make_build
popd
%endif

%install
%make64_install
%if %{with 32bit}
%make32_install
%endif

install -vdm 755 %{buildroot}%{_sysconfdir}
chmod -v 755 %{buildroot}%{_libdir}/libattr.so
ln -fsv ../sys/xattr.h %{buildroot}%{_includedir}/%{name}/xattr.h

# RU: Страницы man уже предоставляются пакетом man-pages.
# EN: Man pages are already provided by the man-pages package.
rm -fv %{buildroot}/%{_libdir}/*.la \
       %{buildroot}%{_mandir}/man5/attr.5*

%if 0%{?with_check}
%check
%make_build check
%endif

%post -p /sbin/ldconfig
%postun -p /sbin/ldconfig

%files
%{_mandir}/man1/*
%{_bindir}/*
%{_libdir}/*.so.*
%{_datadir}/locale/*/LC_MESSAGES/*
%config(noreplace) %{_sysconfdir}/xattr.conf

%files devel
%{_docdir}/%{name}-%{version}/*
%{_libdir}/*.so
%{_mandir}/man3/*
%{_includedir}/%{name}/*
%{_libdir}/pkgconfig/libattr.pc

%if %{with 32bit}
%files_32bit
%endif

%changelog
* Tue Jan 07 2025 NiceOS Team <niceos@ncsgp.ru> - 2.5.2-1
- Initial build for NICE OS
  Первая сборка для НАЙС.ОС
