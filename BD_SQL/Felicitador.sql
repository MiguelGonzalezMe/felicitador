--Metodologías Ágiles
--Equipo VERDE
--BD FELICITADOR

--create database felicitador;

create table profesores (matricula int, nombre varchar(100) not null, apellidos varchar(100
) not null, fecha_nacimiento date not null, email varchar(100) not null, total_Reconocimientos int default 0, status boolean, calificacion float not null, primary key (matricula));


create table correos_Enviados (id_correo int auto_increment, matricula_profesor int, tipo_correo enum("calificacion", "cumpleaños") not null, fecha_correo date not null, primary key (id_Correo), foreign key (matricula_profesor) references profesores (matricula));

