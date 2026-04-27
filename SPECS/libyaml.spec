%bcond_with     32bit

Name:           libyaml
Version:        0.2.5
Release:        1%{?dist}
Summary:        Library for parsing YAML
Summary(ru):    Библиотека для разбора YAML

License:        MIT
URL:            https://pyyaml.org/wiki/LibYAML
Source0:        https://github.com/yaml/libyaml/releases/download/0.2.5/yaml-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

%description
LibYAML is a C library for parsing and emitting YAML documents. It is designed
to be fast and lightweight while remaining compatible with the YAML
specification, making it suitable for use in a wide range of applications.

%description -l ru
LibYAML — C-библиотека для разбора и генерации YAML-документов. Она разработана
как быстрая и лёгкая, при этом сохраняет совместимость со спецификацией YAML,
что делает её удобной для использования в различных приложениях.

%package        devel
Summary:        Development files for libyaml library
Summary(ru):    Файлы разработки для библиотеки libyaml
Requires:       %{name} = %{version}-%{release}

%description -n %{name}-devel
This subpackage contains header files, pkg-config metadata and development
symlinks needed to build applications using libyaml.

%description -l ru -n %{name}-devel
Подпакет содержит заголовочные файлы, метаданные pkg-config и ссылки для
разработки, необходимые для сборки приложений, использующих libyaml.

%if %{with 32bit}
%package_32bit
%endif

%prep
%autosetup -p1 -n yaml-%{version}

%build
mkdir -pv build64
pushd build64
%configure64 --disable-static
%make_build
popd

%if %{with 32bit}
mkdir -pv build32
pushd build32
%configure32 --disable-static
%make_build
popd
%endif

%install
%make64_install
%if %{with 32bit}
%make32_install
%endif

%if 0%{?with_check}
%check
%{__make} %{?_smp_mflags} check
%endif

%post -p /sbin/ldconfig
%postun -p /sbin/ldconfig

%files
%attr(0755,root,root) %{_libdir}/libyaml-0.so.*

%files devel
%{_includedir}/yaml.h
%{_libdir}/libyaml.so
%{_libdir}/pkgconfig/*.pc

%if %{with 32bit}
%files_32bit
%endif

%changelog
* Fri Jan 09 2026 NiceOS Team <niceos@ncsgp.ru> - 0.2.5-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
